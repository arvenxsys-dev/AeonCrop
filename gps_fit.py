"""Seguimiento GPS de ensayos: marcas tomadas caminando y ajuste del diseño a ellas.

Cada marca es un punto conocido del diseño (inicio o fin de una hilera) medido en terreno:
la posición es el PROMEDIO de muchas lecturas del GPS tomadas quieto en el punto (las
lecturas sueltas del teléfono varían 3-5 m; promediadas bajan a ~1-2 m, y con un receptor
externo con corrección RTK llegan a centímetros).

Con las marcas se ajusta el ensayo: dónde empieza, hacia dónde corre (rumbo), cuánto miden
de verdad las hileras (k = largo real / largo del diseño) y la distancia entre hileras.

Dos formas: `fit` mueve el ensayo parejo (todas las hileras iguales; las marcas se promedian)
y `fit_rows` además estira o acorta CADA hilera para que empiece y termine justo en sus marcas.

Marcas de parcela (targets(d, plots=True)): el inicio y el fin de cada parcela. Con ellas
`fit_rows` estira cada TRAMO de la hilera por separado (geo["pw"], ver trial_design.warp). Solo
cambia dónde se dibuja: largos, hoyos, plantas y tratamientos del diseño no se tocan.
"""
from __future__ import annotations

import math
import time

import trial_design as T

M_LAT = T.M_LAT
ENDS = ("head", "tail")              # inicio (cabecera) y fin (pie) de la hilera
END_NAME = {"head": "Inicio", "tail": "Fin"}


# ------------------------------------------------------------------ promedio de lecturas
def average(fixes: list[tuple]) -> dict | None:
    """fixes: [(lat, lon, precisión_m, t_segundos)] → posición promedio y su precisión.

    Pondera cada lectura por 1/precisión², descarta las que se alejan mucho de la mediana
    (saltos del GPS) y estima la precisión con honestidad: las lecturas seguidas del GPS
    no son independientes (el error cambia lento), así que se cuenta ~1 lectura útil cada
    3 s, y nunca se promete menos que la dispersión real de las lecturas.
    """
    fx = [f for f in fixes if f and f[2] and f[2] > 0]
    if not fx:
        return None
    lat0 = sorted(f[0] for f in fx)[len(fx) // 2]
    lon0 = sorted(f[1] for f in fx)[len(fx) // 2]
    kx = M_LAT * math.cos(math.radians(lat0))
    loc = [((f[1] - lon0) * kx, (f[0] - lat0) * M_LAT, f[2], f[3] if len(f) > 3 else 0) for f in fx]
    med_acc = sorted(f[2] for f in loc)[len(loc) // 2]
    keep = [f for f in loc if math.hypot(f[0], f[1]) <= max(3.0, 2.5 * med_acc) and f[2] <= max(3 * med_acc, 5)]
    keep = keep or loc
    w = [1 / max(f[2], .3) ** 2 for f in keep]
    sw = sum(w)
    e = sum(f[0] * wi for f, wi in zip(keep, w)) / sw
    n = sum(f[1] * wi for f, wi in zip(keep, w)) / sw
    spread = math.sqrt(sum(((f[0] - e) ** 2 + (f[1] - n) ** 2) * wi for f, wi in zip(keep, w)) / sw)
    ts = [f[3] for f in keep]
    dur = (max(ts) - min(ts)) if len(ts) > 1 else 0
    n_eff = max(1.0, min(len(keep), 1 + dur / 3.0))
    best = min(f[2] for f in keep)
    acc = max(math.sqrt(1 / sw) * math.sqrt(len(keep) / n_eff), spread / math.sqrt(n_eff), best / 4, .02)
    return {"lat": lat0 + n / M_LAT, "lon": lon0 + e / kx, "acc": round(acc, 2), "n": len(keep),
            "dropped": len(loc) - len(keep), "spread": round(spread, 2), "secs": round(dur, 1)}


def average_moving(fixes: list[tuple], t_mark: float, window: float = 8.0) -> dict | None:
    """Marca tomada SIN detenerse (caminando o en vehículo): la posición en el instante del toque.

    average() promedia y, en movimiento, queda atrás (a 1,4 m/s, un promedio de 3 s queda ~2 m
    detrás). Aquí se ajusta una recta en el tiempo a las lecturas de `window` segundos alrededor de
    t_mark (este y norte, ponderadas por 1/precisión²; sin las que saltan) y se toma su valor en
    t_mark. La precisión es honesta: incluye la incertidumbre de la recta en ese instante (mayor si
    el toque queda en un borde de las lecturas), cuenta ~1 lectura útil cada 3 s y nunca es mejor
    que la de una marca quieta con las mismas lecturas. Con menos de 3 lecturas o menos de 1 s
    de lecturas, None (se pide marcar quieto).
    fixes: [(lat, lon, precisión_m, t_segundos)]. Agrega "speed" (m/s) y "lag" (s): cuánto antes o
    después del toque están las lecturas en promedio."""
    fx = [f for f in fixes if f and len(f) > 3 and f[2] and f[2] > 0 and abs(f[3] - t_mark) <= window]
    if len(fx) < 3 or max(f[3] for f in fx) - min(f[3] for f in fx) < 1.0:
        return None
    lat0, lon0 = fx[len(fx) // 2][0], fx[len(fx) // 2][1]
    kx = M_LAT * math.cos(math.radians(lat0))
    pts = [((f[1] - lon0) * kx, (f[0] - lat0) * M_LAT, f[2], f[3] - t_mark) for f in fx]
    med_acc = sorted(p[2] for p in pts)[len(pts) // 2]
    keep = pts
    for _ in range(2):                         # recta, fuera las lecturas que saltan, otra recta
        fit_ = _line(keep)
        if fit_ is None:
            return None
        (e0, ve), (n0, vn) = fit_
        good = [p for p in pts if math.hypot(p[0] - e0 - ve * p[3], p[1] - n0 - vn * p[3]) <= max(3.0, 2.5 * med_acc)
                and p[2] <= max(3 * med_acc, 5)]
        if len(good) < 3 or good == keep:
            break
        keep = good
    (e0, ve), (n0, vn) = _line(keep)
    w = [1 / max(p[2], .3) ** 2 for p in keep]
    sw = sum(w)
    tb = sum(p[3] * wi for p, wi in zip(keep, w)) / sw
    sxx = sum(wi * (p[3] - tb) ** 2 for p, wi in zip(keep, w))
    # la recta se come 2 grados de libertad por eje: sin corregirlo, la dispersión sale más chica
    dof = len(keep) / max(1, len(keep) - 2)
    res2 = dof * sum(wi * ((p[0] - e0 - ve * p[3]) ** 2 + (p[1] - n0 - vn * p[3]) ** 2) for p, wi in zip(keep, w)) / sw
    dur = max(p[3] for p in keep) - min(p[3] for p in keep)
    n_eff = max(1.0, min(len(keep), 1 + dur / 3.0))
    # varianza de la recta en t_mark (t = 0), con las lecturas correlacionadas (n_eff)
    lever = 1 / sw + (tb ** 2 / sxx if sxx > 0 else 1e9)
    # el desvío lento del GPS se confunde con el movimiento y no se ve en la dispersión: piso
    # supuesto de 0,65 × la precisión que informa el teléfono
    sigma = max(math.sqrt(res2), .65 * med_acc)
    line_acc = sigma * math.sqrt(lever * sw / n_eff)
    # y nunca mejor que quieto: la precisión de cada lectura con las lecturas útiles que hay
    floor = math.sqrt(1 / sw) * math.sqrt(len(keep) / n_eff)
    # lo mismo quieto: las lecturas puestas sobre el punto, con sus desvíos
    f = math.sqrt(dof)
    quiet = average([(lat0 + (n0 + f * (p[1] - n0 - vn * p[3])) / M_LAT, lon0 + (e0 + f * (p[0] - e0 - ve * p[3])) / kx,
                      p[2], p[3]) for p in keep])
    acc = max(line_acc, floor, quiet["acc"] if quiet else 0.0)
    return {"lat": lat0 + n0 / M_LAT, "lon": lon0 + e0 / kx, "acc": round(acc, 2), "n": len(keep),
            "dropped": len(pts) - len(keep), "spread": round(math.sqrt(res2), 2), "secs": round(dur, 1),
            "speed": round(math.hypot(ve, vn), 2), "lag": round(tb, 1), "moving": True}


def _line(pts):
    """Recta ponderada en el tiempo de este y norte: ((e0, ve), (n0, vn)), valores en t = 0."""
    w = [1 / max(p[2], .3) ** 2 for p in pts]
    sw = sum(w)
    tb = sum(p[3] * wi for p, wi in zip(pts, w)) / sw
    sxx = sum(wi * (p[3] - tb) ** 2 for p, wi in zip(pts, w))
    if sxx <= 0:
        return None
    out = []
    for j in (0, 1):
        yb = sum(p[j] * wi for p, wi in zip(pts, w)) / sw
        slope = sum(wi * (p[3] - tb) * (p[j] - yb) for p, wi in zip(pts, w)) / sxx
        out.append((yb - slope * tb, slope))
    return tuple(out)


# ------------------------------------------------------------------ marcas del diseño
def plot_key(row: int, code: str, rep: int, occ: int, end: str) -> str:
    """Clave de la marca de inicio («a») o fin («b») de una parcela: «3:p:T2|1#0:a» (hilera 3,
    tratamiento T2, repetición 1, primera vez en la hilera). No choca con «3:head» ni «3:tail»."""
    return f"{row}:p:{code}|{rep}#{occ}:{end}"


def targets(d: dict, plots: bool = False) -> list[dict]:
    """Los puntos que se pueden marcar: inicio y fin de cada hilera (u, v en metros) y, con
    plots, el inicio y fin de cada parcela (una parcela cortada por un drenaje o chicote es una).

    Un mismo punto es una sola marca: si una parcela termina donde empieza la siguiente, la marca
    lleva la clave del inicio de la siguiente y «also» con la del fin de la anterior; si empieza o
    termina en el extremo de la hilera, vale la marca de ese extremo. end: head | tail | plot."""
    d = T.normalize(d)
    out = []
    for i, row in enumerate(d["rows"]):
        L = T.row_length(row, d["spacing"])
        if L <= 0:
            continue
        v = i * d["row_gap"]
        head = {"key": f"{i}:head", "row": i, "end": "head", "row_name": row["name"], "also": [],
                "label": f"{END_NAME['head']} · {row['name']}", "u": 0.0, "v": v}
        tail = {"key": f"{i}:tail", "row": i, "end": "tail", "row_name": row["name"], "also": [],
                "label": f"{END_NAME['tail']} · {row['name']}", "u": L, "v": v}
        mid: list[dict] = []
        if plots:
            pos, seen = T.positions(row, d["spacing"]), {}
            for g in T.groups(row):
                occ = seen[(g["code"], g["rep"])] = seen.get((g["code"], g["rep"]), -1) + 1
                name = _plot_name(d, g)
                for end, u in (("a", pos[g["parts"][0]][0]), ("b", pos[g["parts"][-1]][1])):
                    key = plot_key(i, g["code"], g["rep"], occ, end)
                    text = f"{'Inicio' if end == 'a' else 'Fin'} de {name}"
                    at = head if u <= 1e-6 else tail if u >= L - 1e-6 else next(
                        (t for t in mid if abs(t["u"] - u) < 1e-6), None)
                    if at is None:
                        at = {"key": key, "row": i, "end": "plot", "row_name": row["name"], "also": [],
                              "texts": [text], "u": round(u, 4), "v": v}
                        mid.append(at)
                    elif at["end"] == "plot" and end == "a":     # fin de una e inicio de la otra
                        at["also"].append(at["key"])
                        at["key"] = key
                        at["texts"].append(text)
                    else:
                        at["also"].append(key)
                        if at["end"] == "plot":
                            at["texts"].append(text)
        for t in mid:                          # «Fin de A · Rep. I / inicio de B · Rep. I · Hilera 3»
            texts = t.pop("texts")
            t["label"] = " / ".join([texts[0]] + [x[0].lower() + x[1:] for x in texts[1:]]) + f" · {row['name']}"
        out += [head] + sorted(mid, key=lambda t: t["u"]) + [tail]
    return out


def _plot_name(d: dict, g: dict) -> str:
    reps = d.get("reps") or []
    rep = reps[g["rep"]]["name"] if g["rep"] < len(reps) else f"R{g['rep'] + 1}"
    return f"{g['code']} · {rep}"


def _target_map(d: dict, plots: bool = False) -> dict:
    """{clave: target}, también con las claves de «also» (la misma marca sirve para las dos)."""
    out = {}
    for t in targets(d, plots):
        out[t["key"]] = t
        for k in t["also"]:
            out.setdefault(k, t)
    return out


def marks(d: dict) -> dict:
    """{clave: marca} guardadas en el diseño (d["gps"]["marks"])."""
    return {m["key"]: m for m in ((d.get("gps") or {}).get("marks") or []) if m.get("key")}


def set_mark(d: dict, key: str, avg: dict | None) -> None:
    """Guarda (o quita, con avg=None) la marca `key` en el diseño."""
    g = d.setdefault("gps", {})
    ms = [m for m in (g.get("marks") or []) if m.get("key") != key]
    if avg:
        ms.append({"key": key, "lat": round(avg["lat"], 8), "lon": round(avg["lon"], 8), "acc": avg.get("acc"),
                   "n": avg.get("n", 1), "t": avg.get("t") or time.strftime("%Y-%m-%dT%H:%M:%S")})
    g["marks"] = sorted(ms, key=lambda m: (int(m["key"].split(":")[0]), m["key"]))


def nudge(d: dict, key: str, de: float, dn: float) -> None:
    """Corre una marca (de, dn) metros al este/norte (corrección fina a mano)."""
    m = marks(d).get(key)
    if not m:
        return
    m = dict(m)
    m["lat"] += dn / M_LAT
    m["lon"] += de / (M_LAT * math.cos(math.radians(m["lat"])))
    m["edited"] = True
    set_mark(d, key, None)
    d["gps"]["marks"].append(m)
    d["gps"]["marks"].sort(key=lambda x: (int(x["key"].split(":")[0]), x["key"]))


# ------------------------------------------------------------------ ajuste
def _procrustes(P, Q, W):
    """Rotación + traslación (sin escala) que lleva P (diseño) a Q (terreno). → (ang, tx, ty)."""
    sw = sum(W)
    pc = (sum(p[0] * w for p, w in zip(P, W)) / sw, sum(p[1] * w for p, w in zip(P, W)) / sw)
    qc = (sum(q[0] * w for q, w in zip(Q, W)) / sw, sum(q[1] * w for q, w in zip(Q, W)) / sw)
    a = b = 0.0
    for p, q, w in zip(P, Q, W):
        px, py, qx, qy = p[0] - pc[0], p[1] - pc[1], q[0] - qc[0], q[1] - qc[1]
        a += w * (px * qx + py * qy)
        b += w * (px * qy - py * qx)
    ang = math.atan2(b, a)
    c, s = math.cos(ang), math.sin(ang)
    return ang, qc[0] - (c * pc[0] - s * pc[1]), qc[1] - (s * pc[0] + c * pc[1])


def fit(d: dict, ms: dict | None = None, side: int | None = None, move_only: bool = False) -> dict | None:
    """Ajusta el ensayo a sus marcas GPS.

    Devuelve {"geo": {lat, lon, bearing, side, k}, "row_gap", "rms", "res": {clave: m},
    "solved": [...qué se pudo calcular], "al_reves": bool} o None sin marcas. «al_reves»: con las
    marcas, la Hilera 1 quedó al este (las hileras se numeran de oeste a este); no se corrige,
    porque las marcas son mediciones: la pantalla lo avisa.
    Con 1 marca: solo se traslada (rumbo actual). Con 2+ en una hilera: también el rumbo
    y el largo real. Con hileras distintas: también la distancia entre hileras y el lado.
    move_only: solo trasladar (ensayo ya ubicado con marcas de un solo extremo: si la cabecera
    va en diagonal, calcular el rumbo con ellas giraba el ensayo entero).
    """
    d = T.normalize(d)
    ms = ms if ms is not None else marks(d)
    tg = {t["key"]: t for t in targets(d)}
    pts = [(tg[k], m) for k, m in ms.items() if k in tg]
    if not pts:
        return None
    lat0 = sum(m["lat"] for _t, m in pts) / len(pts)
    lon0 = sum(m["lon"] for _t, m in pts) / len(pts)
    kx = M_LAT * math.cos(math.radians(lat0))
    Q = [((m["lon"] - lon0) * kx, (m["lat"] - lat0) * M_LAT) for _t, m in pts]
    W = [1 / max(float(m.get("acc") or 3), .05) ** 2 for _t, m in pts]
    us, rows = [t["u"] for t, _m in pts], [t["row"] for t, _m in pts]
    cur = d["geo"] or {"bearing": T.default_bearing(d), "side": T.default_side(d, T.default_bearing(d))}
    solve_rot = len(set(us)) > 1 or len(set(rows)) > 1
    solve_k = len(set(us)) > 1
    solve_gap = len(set(rows)) > 1
    if move_only:
        solve_rot = solve_k = solve_gap = False
    k, gap = float(cur.get("k", 1.0)), d["row_gap"]
    best = None
    for sd in ([side] if side else ([1, -1] if solve_gap else [cur.get("side", 1)])):
        kk, gg = k, gap
        for _it in range(30):
            # diseño en metros: x = este, y = norte con rumbo 0 (u hacia el norte, v hacia el este*lado)
            P = [(sd * t["row"] * gg, kk * t["u"]) for t, _m in pts]
            if solve_rot:
                ang, tx, ty = _procrustes(P, Q, W)
            else:
                ang = -math.radians(cur["bearing"])
                c, s = math.cos(ang), math.sin(ang)
                sw = sum(W)
                tx = sum((q[0] - (c * p[0] - s * p[1])) * w for p, q, w in zip(P, Q, W)) / sw
                ty = sum((q[1] - (s * p[0] + c * p[1])) * w for p, q, w in zip(P, Q, W)) / sw
            if not (solve_k or solve_gap):
                break
            # con la rotación fija: el largo real (k) y la distancia entre hileras (gg)
            c, s = math.cos(ang), math.sin(ang)
            loc = [(c * (q[0] - tx) + s * (q[1] - ty), -s * (q[0] - tx) + c * (q[1] - ty)) for q in Q]
            if solve_k:
                num = sum(w * t["u"] * l[1] for (t, _m), l, w in zip(pts, loc, W))
                den = sum(w * t["u"] ** 2 for (t, _m), w in zip(pts, W))
                kk = min(1.5, max(.67, num / den)) if den else kk
            if solve_gap:
                num = sum(w * sd * t["row"] * l[0] for (t, _m), l, w in zip(pts, loc, W))
                den = sum(w * t["row"] ** 2 for (t, _m), w in zip(pts, W))
                gg = min(10.0, max(.5, num / den)) if den else gg
        c, s = math.cos(ang), math.sin(ang)
        P = [(sd * t["row"] * gg, kk * t["u"]) for t, _m in pts]
        res = {}
        for (t, _m), p, q in zip(pts, P, Q):
            res[t["key"]] = round(math.hypot(c * p[0] - s * p[1] + tx - q[0], s * p[0] + c * p[1] + ty - q[1]), 2)
        rms = math.sqrt(sum(r ** 2 for r in res.values()) / len(res))
        if best is None or rms < best["rms"] - 1e-6:
            # el origen (u=0, v=0) en terreno y el rumbo de las hileras (u) desde el norte
            bearing = (-math.degrees(ang)) % 360
            best = {"geo": {"lat": lat0 + ty / M_LAT, "lon": lon0 + tx / kx, "bearing": round(bearing, 3),
                            "side": sd, **({"k": round(kk, 4)} if solve_k else ({"k": k} if k != 1 else {}))},
                    "row_gap": round(gg, 3), "rms": round(rms, 2), "res": res,
                    "solved": ["posición"] + (["rumbo"] if solve_rot else []) + (["largo real"] if solve_k else [])
                    + (["distancia entre hileras"] if solve_gap else [])}
    if best is not None:
        best["al_reves"] = T.side_reversed(best["geo"])
    return best


def current_ends(d: dict, plots: bool = False) -> dict:
    """{clave: (lat, lon)} de los extremos de las hileras como están ubicados hoy; con plots,
    también los límites de las parcelas (con sus claves «also»)."""
    d = T.normalize(d)
    if not d["geo"]:
        return {}
    refresh(d)
    return {k: T.to_latlon(d["geo"], *T.warp(d["geo"], t["row"], t["u"], t["v"]))
            for k, t in _target_map(d, plots).items()}


def next_target(d: dict, ms: dict | None = None, row: int | None = None) -> dict | None:
    """El punto que conviene proponer ahora, recorriendo la hilera en el sentido en que se va
    marcando (de la cabecera al pie o al revés): el siguiente sin marca en ese sentido; si en ese
    sentido no queda, el más cercano hacia atrás; con la hilera completa, la vecina siguiente,
    empezando por el extremo donde se terminó (recorrido de ida y vuelta). row: la hilera en que
    se está (por defecto, la de la última marca). None si ya está todo marcado."""
    d = T.normalize(d)
    ms = ms if ms is not None else marks(d)
    tg = targets(d, plots=True)
    tmap = _target_map(d, plots=True)
    done = {tmap[k]["key"] for k in ms if k in tmap}
    seq = sorted((m for m in ms.values() if m.get("key") in tmap), key=lambda m: m.get("t") or "")
    last = tmap[seq[-1]["key"]] if seq else None
    prev = next((tmap[m["key"]] for m in reversed(seq[:-1]) if tmap[m["key"]]["row"] == (last or {}).get("row")
                 and tmap[m["key"]]["key"] != last["key"]), None) if last else None
    rows = sorted({t["row"] for t in tg})
    if not rows:
        return None
    if row is None:
        row = last["row"] if last else rows[0]
    far = max((t["u"] for t in tg if last and t["row"] == last["row"]), default=0) / 2
    if last and last["row"] == row:
        # con una sola marca en la hilera, se viene del extremo más cercano a ella
        here = last["u"]
        sense = (1 if last["u"] > prev["u"] else -1) if prev else (-1 if last["u"] > far else 1)
    else:
        # hilera recién empezada: por el extremo donde quedó la última marca de la otra (ida y vuelta)
        here, sense = None, (-1 if last and last["u"] > far else 1)
    mine = [t for t in tg if t["row"] == row and t["key"] not in done]
    if mine:
        if here is None:
            return (min if sense > 0 else max)(mine, key=lambda t: t["u"])
        ahead = [t for t in mine if (t["u"] - here) * sense > 0]
        return min(ahead or mine, key=lambda t: abs(t["u"] - here))
    # hilera completa: la vecina en el orden de las hileras, desde el extremo donde se terminó
    order = [r for r in rows if r > row] + [r for r in reversed(rows) if r < row]
    for r in order:
        left = [t for t in tg if t["row"] == r and t["key"] not in done]
        if left:
            return (max if sense > 0 else min)(left, key=lambda t: t["u"])
    return None


def _uv(geo: dict, lat: float, lon: float) -> tuple[float, float]:
    """Al revés que T.to_latlon: (u, v) del diseño de un punto en terreno."""
    t = math.radians(geo["bearing"])
    s, c = math.sin(t), math.cos(t)
    e = (lon - geo["lon"]) * M_LAT * math.cos(math.radians(geo["lat"]))
    n = (lat - geo["lat"]) * M_LAT
    return (e * s + n * c) / geo.get("k", 1.0), (e * c - n * s) * geo.get("side", 1)


def _between(known: dict, row: int) -> tuple[float, float]:
    """Corrección (du, dv) de una hilera sin marcar: proporcional entre las marcadas vecinas."""
    lo = max((r for r in known if r <= row), default=None)
    hi = min((r for r in known if r >= row), default=None)
    if lo is None or hi is None or lo == hi:
        return known[lo if lo is not None else hi]
    f = (row - lo) / (hi - lo)
    return tuple(a + (b - a) * f for a, b in zip(known[lo], known[hi]))


SEED_ACC = 60.0          # peso ínfimo de la ubicación anterior: solo decide lo que no se marcó


def fit_rows(d: dict, ms: dict | None = None, ends: dict | None = None) -> dict | None:
    """Como `fit`, pero cada hilera empieza y termina justo en sus marcas.

    La hilera se estira o acorta entera (las parcelas conservan sus proporciones). Las hileras
    sin marcar siguen a las marcadas: la corrección se reparte entre las vecinas. Si solo se
    marcaron finales, los inicios quedan donde estaban (y al revés). `ends`: dónde están hoy
    los extremos (current_ends; para un ensayo sobre las hileras del plano, los de esas).

    Agrega a lo que da `fit`: "rows" = [{row, name, m, design}] con el largo real y el del
    diseño. Sin poder hacerlo (sin ubicar y con un solo tipo de marca, o una hilera quedaría
    a menos de la mitad o más del doble) da el ajuste parejo, con "warn" si hay algo raro.
    """
    d = T.normalize(d)
    tg = {t["key"]: t for t in targets(d)}
    every = ms if ms is not None else marks(d)
    ms = {k: m for k, m in every.items() if k in tg}
    if not ms:
        if not d["geo"] or not _plot_marks(d, every):
            return None
        # solo marcas de parcelas: el ensayo queda donde está y se ajustan sus tramos
        r = {"geo": dict(d["geo"]), "row_gap": d["row_gap"], "rms": 0.0, "res": {}, "solved": []}
        return _with_pieces(d, r, every)
    ends = {k: p for k, p in (ends or current_ends(d)).items() if k in tg}
    strong = dict(ms)
    for end in ENDS:
        if any(tg[k]["end"] == end for k in ms):
            continue
        fixed = {k: {"lat": p[0], "lon": p[1], "acc": 1.0} for k, p in ends.items() if tg[k]["end"] == end}
        if not fixed:
            return fit(d, ms)
        strong.update(fixed)
    weak = {k: {"lat": p[0], "lon": p[1], "acc": SEED_ACC} for k, p in ends.items() if k not in strong}
    r = fit(d, {**weak, **strong})
    geo = r["geo"]
    d2 = dict(d, row_gap=r["row_gap"])
    tg = {t["key"]: t for t in targets(d2)}
    fix: dict = {end: {} for end in ENDS}
    for k, m in strong.items():
        t = tg[k]
        u, v = _uv(geo, m["lat"], m["lon"])
        fix[t["end"]][t["row"]] = (u - t["u"], v - t["v"])
    adj, info = [], []
    for i, row in enumerate(d["rows"]):
        L = T.row_length(row, d["spacing"])
        if L <= 0:
            adj.append([0.0, 0.0, 0.0, 0.0])
            continue
        (u0, v0), (u1, v1) = _between(fix["head"], i), _between(fix["tail"], i)
        adj.append([round(u0, 4), round((u1 - u0) / L, 7), round(v0, 4), round((v1 - v0) / L, 7)])
        real = (L + u1 - u0) * geo.get("k", 1.0)
        if not .5 <= real / L <= 2:
            out = fit(d, ms)
            out["warn"] = (f"{row['name']} quedaría de {real:.0f} m y en el diseño mide {L:.0f} m: "
                           "revise que la marca sea de esa hilera y de ese extremo.")
            return out
        info.append({"row": i, "name": row["name"], "m": round(real, 1), "design": round(L, 1),
                     "marked": any(f"{i}:{e}" in ms for e in ENDS)})
    off = [r["res"][k] for k in ms]
    geo["adj"] = adj
    r.update(rows=info, res={k: 0.0 for k in ms}, rms=round(math.sqrt(sum(x * x for x in off) / len(off)), 2),
             solved=["posición", "rumbo", "largo de cada hilera"]
             + (["distancia entre hileras"] if len(d["rows"]) > 1 else []))
    return _with_pieces(d, r, every)


# ------------------------------------------------------------------ tramos entre parcelas
PIECE_S = 1.5        # m: cuánto puede diferir de verdad un límite de parcela de lo que da el
#                      diseño estirado (supuesto). Pondera cada marca: con precisión ±acc se usa
#                      PIECE_S² / (PIECE_S² + acc²) de la corrección (RTK ≈ toda; teléfono, menos)
PIECE_RATIO = (.5, 2.0)    # un tramo no puede quedar a menos de la mitad ni a más del doble…
PIECE_MIN = .1             # …ni medir menos que esto (m), salvo que la precisión lo explique


def _plot_marks(d: dict, ms: dict) -> dict:
    tg = _target_map(d, plots=True)
    out = {}
    for k, m in ms.items():
        t = tg.get(k)
        if t and t["end"] == "plot" and m.get("lat") is not None:
            prev = out.get(t["key"])
            if prev is None or float(m.get("acc") or 3) < float(prev[1].get("acc") or 3):
                out[t["key"]] = (t, m)          # dos marcas del mismo punto: la más precisa
    return out


FULL_KEY = "pieces_full"     # d["gps"][FULL_KEY] = True: las marcas de parcela se usan tal cual


def set_full(d: dict, full: bool) -> None:
    """Elige cómo pesan las marcas de parcela: tal cual (True) o según su precisión (False, lo
    sugerido). Se guarda en el diseño, para que refresh() y la web den lo mismo."""
    g = d.setdefault("gps", {})
    if full:
        g[FULL_KEY] = True
    else:
        g.pop(FULL_KEY, None)


def is_full(d: dict) -> bool:
    return bool((d.get("gps") or {}).get(FULL_KEY))


def pieces(d: dict, geo: dict, ms: dict | None = None, info: list | None = None) -> tuple[list, list]:
    """(geo["pw"], avisos) para `geo` (con su adj) y las marcas de parcelas.

    Cada marca corre su punto de la hilera hacia donde se midió, ponderada por su precisión (o
    tal cual, con is_full(d)). info: si se da una lista, se le agrega por marca {"key", "label",
    "asked": m que pedía correr, "applied": m que se corrió, "used"}. Una
    marca que deja un tramo dado vuelta o un estiramiento que la precisión del GPS no explica no
    se usa: va a los avisos [{"key", "label", "text"}]."""
    full = is_full(d)
    d = T.normalize(d)
    ms = _plot_marks(d, ms if ms is not None else marks(d))
    gap = d["row_gap"]
    pw: list = [[] for _ in d["rows"]]
    warns = []
    k = geo.get("k", 1.0)
    for i, row in enumerate(d["rows"]):
        L = T.row_length(row, d["spacing"])
        lin = dict(geo, pw=None)
        mine = []
        for t, m in ms.values():
            if t["row"] == i:
                U, V = _uv(geo, m["lat"], m["lon"])
                Ul, Vl = T.warp(lin, i, t["u"], t["v"])
                mine.append((abs(U - Ul), float(m.get("acc") or 3), t, U, V, Ul, Vl))
        if L <= 0 or not mine:
            continue
        # Primero las que menos se alejan del diseño (y las más precisas): si dos quedaron cambiadas,
        # ninguna de las dos se usa, en vez de aceptar la primera y culpar a las que siguen.
        mine.sort(key=lambda x: (round(x[0], 2), x[1]))
        knots: list = []                       # [u, du, dv, acc]
        for _d, acc, t, U, V, Ul, Vl in mine:
            off = (V - Vl) * k
            asked = math.hypot(U - Ul, V - Vl) * k
            f = 1.0 if full else PIECE_S ** 2 / (PIECE_S ** 2 + acc ** 2)
            row_info = {"key": t["key"], "label": t["label"], "asked": round(asked, 2), "applied": 0.0, "used": False}
            if info is not None:
                info.append(row_info)
            if abs(off) > gap / 2 + 2 * acc:
                warns.append({"key": t["key"], "label": t["label"],
                              "text": f"quedó a {_m(abs(off))} m de su hilera: ¿es de otra hilera? No se usó."})
                continue
            cand = sorted(knots + [[t["u"], (U - Ul) * f, (V - Vl) * f, acc]])
            bad = _bad_piece(lin, i, L, cand)
            if bad:
                warns.append({"key": t["key"], "label": t["label"], "text": bad + " No se usó; revise la marca."})
                continue
            knots = cand
            row_info.update(applied=round(asked * f, 2), used=True)
        if knots:
            pw[i] = [[0.0, 0.0, 0.0]] + [[round(u, 4), round(a, 4), round(b, 4)] for u, a, b, _acc in knots] \
                + [[round(L, 4), 0.0, 0.0]]
    return (pw if any(pw) else []), warns


def _m(v: float) -> str:
    """Metros con un decimal y coma, como en el resto de la app: «9,1»."""
    return f"{v:.1f}".replace(".", ",")


def _bad_piece(lin: dict, row: int, L: float, knots: list) -> str:
    """Texto del problema si los nodos dejan un tramo dado vuelta o con un largo increíble."""
    k = lin.get("k", 1.0)
    pts = [(0.0, T.warp(lin, row, 0.0, 0)[0], .5)] + [
        (u, T.warp(lin, row, u, 0)[0] + du, acc) for u, du, _dv, acc in knots] + [(L, T.warp(lin, row, L, 0)[0], .5)]
    for (u0, p0, a0), (u1, p1, a1) in zip(pts, pts[1:]):
        design, real = (u1 - u0) * k, (p1 - p0) * k
        if design <= 0:
            continue
        noise = 2 * math.hypot(a0, a1)
        if real <= PIECE_MIN:
            return (f"queda {'antes' if real < 0 else 'encima'} de la marca anterior en la hilera "
                    f"(el tramo de {_m(design)} m se daría vuelta).")
        if not PIECE_RATIO[0] <= real / design <= PIECE_RATIO[1] and abs(real - design) > noise:
            return (f"dejaría un tramo de {_m(design)} m en {_m(real)} m, más de lo que explica la "
                    f"precisión del GPS (±{_m(noise / 2)} m).")
    return ""


def _with_pieces(d: dict, r: dict, ms: dict) -> dict:
    d2 = dict(d, row_gap=r["row_gap"])
    info: list = []
    pw, warns = pieces(d2, r["geo"], ms, info)
    if info:
        r["pieces"] = info
        r["pieces_full"] = is_full(d)
    if pw:
        r["geo"]["pw"] = pw
        r["solved"] = r["solved"] + ["largo de cada tramo"]
    if warns:
        r["marks_warn"] = warns
    # distancia (m) de cada marca de parcela a donde quedó su punto (también de las no usadas)
    pm = _plot_marks(d2, ms)
    if pm:
        geo, res = r["geo"], dict(r.get("res") or {})
        for t, m in pm.values():
            p = T.to_latlon(geo, *T.warp(geo, t["row"], t["u"], t["v"]))
            res[m.get("key") or t["key"]] = round(distance_m(*p, m["lat"], m["lon"]), 2)
        r["res"] = res
    return r


def refresh(d: dict) -> bool:
    """Si el diseño tiene marcas de parcelas pero su ubicación perdió el ajuste por tramos (una
    versión anterior de la app lo descarta al guardar), lo vuelve a calcular desde las marcas.
    No mueve nada más. True si cambió d["geo"]."""
    geo = d.get("geo")
    if not geo or geo.get("pw") or not any(":p:" in k for k in marks(d)) \
            or not _plot_marks(T.normalize(d), marks(d)):
        return False
    pw, _w = pieces(d, geo)
    if pw:
        d["geo"] = dict(geo, pw=pw)
    return bool(pw)


def apply(d: dict, result: dict) -> None:
    """Deja el ensayo ubicado según el ajuste GPS (reemplaza la ubicación anterior)."""
    d["geo"] = dict(result["geo"])
    d["row_gap"] = result["row_gap"]
    d.pop("field", None)                 # ya no sigue las hileras del plano: manda el GPS
    d.pop("map_off", None)
    g = d.setdefault("gps", {})
    g["fit"] = {"rms": result["rms"], "solved": result["solved"], "t": time.strftime("%Y-%m-%dT%H:%M:%S")}


def predicted(d: dict, key: str) -> tuple[float, float] | None:
    """Dónde debería estar el punto `key` según la ubicación actual del ensayo (para guiar)."""
    d = T.normalize(d)
    if not d["geo"]:
        return None
    return current_ends(d, plots=True).get(key)


def distance_m(lat1, lon1, lat2, lon2) -> float:
    kx = M_LAT * math.cos(math.radians((lat1 + lat2) / 2))
    return math.hypot((lon2 - lon1) * kx, (lat2 - lat1) * M_LAT)


def bearing_deg(lat1, lon1, lat2, lon2) -> float:
    kx = M_LAT * math.cos(math.radians((lat1 + lat2) / 2))
    return math.degrees(math.atan2((lon2 - lon1) * kx, (lat2 - lat1) * M_LAT)) % 360


# ------------------------------------------------------------------ ajustar y volver (app y web)
# Antes en ui/gps_fit_ui.py; aquí para que la web (Pyodide, sin Kivy) use lo mismo.
import copy as _copy  # noqa: E402

PLACEMENT = ("geo", "row_gap", "field", "map_off")      # lo que cambia al ajustar con las marcas


def compute_fit(d: dict, ends: dict, mode: str = "") -> dict | None:
    """El ajuste del ensayo `d` a sus marcas (sin guardar). ends: dónde están hoy los extremos de las hileras."""
    if not mode:                              # solo inicios: el ensayo entero se corre a ellos
        mode = "rows" if any(k.endswith(":tail") or ":p:" in k for k in marks(d)) else "whole"
    # «Todo parejo» en un ensayo sobre las hileras del plano: parte de cómo está dibujado
    one_end = len({k.split(":")[1] for k in marks(d)}) == 1
    return fit_rows(d, ends=ends) if mode == "rows" else fit(placed(d, ends), move_only=bool(ends) and one_end)


def placed(d: dict, ends: dict) -> dict:
    """El diseño con su ubicación actual en «geo» (si sigue las hileras del plano, la de esas)."""
    if d.get("field") and ends:
        cur = fit(d, {k: {"lat": p[0], "lon": p[1], "acc": 1.0} for k, p in ends.items()})
        if cur:
            return dict(d, geo=cur["geo"], row_gap=cur["row_gap"])
    return d


def pending_fit(d: dict) -> bool:
    """Tiene marcas GPS pero nunca se ajustó a ellas (y la persona no lo deshizo a propósito)."""
    g = d.get("gps") or {}
    return bool(d.get("rows") and marks(d) and not g.get("fit") and not g.get("fit_off"))


def remember(d: dict) -> None:
    """Guarda en el propio diseño cómo estaba ubicado antes de ajustarlo (gps["before"]), para poder volver
    aunque se cierre la app."""
    d.setdefault("gps", {})["before"] = {k: _copy.deepcopy(d[k]) for k in PLACEMENT if d.get(k) is not None}


def can_restore(d: dict) -> bool:
    g = d.get("gps") or {}
    return bool(g.get("fit") and isinstance(g.get("before"), dict))


def restore(d: dict) -> bool:
    """Vuelve a la ubicación de antes del ajuste; las marcas quedan y no se reajusta solo."""
    if not can_restore(d):
        return False
    g = d["gps"]
    for k in PLACEMENT:
        d.pop(k, None)
    d.update(_copy.deepcopy(g.pop("before")))
    g.pop("fit", None)
    g["fit_off"] = True
    return True


AL_REVES = ("Con estas marcas la Hilera 1 queda al este de la última, al revés de lo normal (con el norte "
            "arriba, la Hilera 1 es la más al oeste). Revise que cada marca sea de su hilera y de su extremo; no "
            "se cambió nada solo.")


def fit_warnings(r: dict) -> list[str]:
    """Avisos de un ajuste por revisar antes de guardarlo (no cambian nada solos)."""
    return [t for t in (r.get("warn"), AL_REVES if r.get("al_reves") else None) if t]


# ------------------------------------------------------------------ mover, agregar o quitar hileras
def _remap_list(lst, order, fill):
    if not isinstance(lst, list):
        return lst
    return [_copy.deepcopy(lst[i]) if i is not None and i < len(lst) else _copy.deepcopy(fill) for i in order]


def _remap_index_dict(dd, order):
    if not isinstance(dd, dict):
        return dd
    return {str(new): v for new, i in enumerate(order) if i is not None and str(i) in dd for v in [dd[str(i)]]}


def _remap_place(p: dict, order: list) -> None:
    """geo.adj, geo.pw, field.keys, field.shifts y field.sizes de una ubicación (la actual o gps.before)."""
    g = p.get("geo")
    if isinstance(g, dict):
        if g.get("adj") is not None:
            g["adj"] = _remap_list(g["adj"], order, [0.0, 0.0, 0.0, 0.0])
        if g.get("pw") is not None:
            g["pw"] = _remap_list(g["pw"], order, [])
    f = p.get("field")
    if isinstance(f, dict):
        if f.get("keys") is not None:
            f["keys"] = _remap_list(f["keys"], order, None)
        for k in ("shifts", "sizes"):
            if f.get(k) is not None:
                f[k] = _remap_index_dict(f[k], order)


def remap_rows(d: dict, order: list, rows: list | None = None) -> dict:
    """Las hileras del diseño cambiaron de lugar, se agregaron o se quitaron: todo lo indexado por
    hilera las sigue (marcas GPS, geo.adj, geo.pw, field.keys/shifts/sizes, gps.rows y lo mismo
    en gps.before). Cambia `d` y devuelve {"warnings", "fit", "refit"}.

    order: por cada hilera NUEVA, el índice que tenía antes, o None si es nueva. Las que no
    aparecen se quitaron. Un índice repetido (hilera duplicada) es una hilera nueva desde la
    segunda vez: sus marcas no se copian. rows: las hileras ya editadas (una por elemento de order);
    sin ellas, se reordenan las de d (las nuevas quedan vacías). Si el ensayo estaba ajustado con
    GPS y quedan marcas, se reajusta conservando cómo estaba antes; si así la Hilera 1 quedaría al
    este o no se puede, la ubicación queda como está y se avisa."""
    old = d.get("rows") or []
    n_old = len(old)
    seen, clean = set(), []
    for i in order:
        if i is not None:
            i = int(i)
            if not 0 <= i < n_old:
                raise ValueError(f"La hilera {i + 1} no existe en el diseño (tiene {n_old}).")
            if i in seen:
                i = None                               # duplicada: es nueva
            else:
                seen.add(i)
        clean.append(i)
    order = clean
    if rows is not None:
        if len(rows) != len(order):
            raise ValueError("Las hileras no calzan con el orden.")
        d["rows"] = list(rows)
    else:
        d["rows"] = [_copy.deepcopy(old[i]) if i is not None else {"name": f"Hilera {k + 1}", "items": []}
                     for k, i in enumerate(order)]
    new_of = {i: k for k, i in enumerate(order) if i is not None}
    g = d.get("gps") or {}                    # sin GPS no se agrega nada: la app mira si «gps» existe
    ms = []
    for m in g.get("marks") or []:
        head, _, rest = str(m.get("key", "")).partition(":")
        if head.isdigit() and int(head) in new_of:
            ms.append(dict(m, key=f"{new_of[int(head)]}:{rest}"))
    if "marks" in g:
        g["marks"] = sorted(ms, key=lambda m: (int(m["key"].split(":")[0]), m["key"]))
    _remap_place(d, order)
    if isinstance(g.get("before"), dict):
        _remap_place(g["before"], order)
    if isinstance(g.get("rows"), dict) and isinstance(g["rows"].get("keys"), list):
        g["rows"]["keys"] = _remap_list(g["rows"]["keys"], order, None)
    out = {"warnings": [], "fit": None, "refit": False}
    if g.get("fit") and marks(d):
        r = compute_fit(d, {})
        if r and not r.get("al_reves"):
            if not can_restore(d):
                remember(d)
            apply(d, r)
            g = d["gps"]
            g.pop("fit_off", None)
            out.update(fit=r, refit=True)
            out["warnings"] += [w["text"] for w in r.get("marks_warn") or []]
        else:
            out["fit"] = r
            out["warnings"].append(
                (AL_REVES if r else "No se pudo volver a ajustar con las marcas que quedan.")
                + " La ubicación quedó como estaba.")
    return out


def _stored_key(d: dict, key: str) -> str | None:
    """La clave con que está guardada la marca de ese punto (la pedida, o la otra del mismo punto
    si es un límite compartido o un extremo de la hilera), o None si no hay marca."""
    ms = marks(d)
    if key in ms:
        return key
    t = _target_map(d, plots=True).get(key)
    return next((k for k in ([t["key"]] + t["also"] if t else []) if k in ms), None)


def fit_json(design_json: str, action: str, opts_json: str = "{}") -> str:
    """Para la web (Pyodide), como trial_design.footprint_json: recibe el diseño en JSON y devuelve
    {"ok", "design", "fit", "warnings", "can_restore", "full", "error"}.

    action:
    * «calcular»: el ajuste a sus marcas, sin cambiar el diseño (para mostrarlo antes de guardar).
    * «ajustar»: guarda cómo estaba (remember) y lo deja ajustado (apply).
    * «volver»: a como estaba antes del ajuste (restore).
    * «tal_cual»: opts {"full": true/false}: las marcas de parcela tal cual o según su precisión.
    * «hileras»: opts {"orden": [índice anterior o null por hilera nueva], "rows": [...] (opcional,
      ya editadas)}: se movieron, agregaron o quitaron hileras (remap_rows).
    * «quitar»: opts {"key"}: quita esa marca.
    * «corregir»: opts {"key", "de", "dn"}: corre la marca de metros al este y dn al norte.
      Las dos aceptan claves de parcela y sus «also»; sin esa marca, ok false y error. Como en la
      app: si el ensayo estaba ajustado y quedan marcas, se reajusta conservando cómo estaba antes
      del primer ajuste; si así la Hilera 1 quedaría al este, no se aplica y se avisa. Al quitar la
      última marca, la ubicación queda igual.
    opts: {"ends": {clave: [lat, lon]} (dónde están hoy los extremos, si sigue las hileras del
    plano), "mode": "" | "rows" | "whole", "again": true si ya se ajustó en esta visita (probar «tal
    cual» o «parejo» no debe tapar cómo estaba al principio)}. «calcular» nunca cambia el diseño."""
    import json
    d = T.normalize(json.loads(design_json))
    opts = json.loads(opts_json or "{}") or {}
    ends = {k: tuple(v) for k, v in (opts.get("ends") or {}).items()}
    out = {"ok": False, "design": d, "fit": None, "warnings": [], "error": ""}
    if action == "tal_cual":
        set_full(d, bool(opts.get("full")))
        out["ok"] = True
    elif action == "volver":
        out["ok"] = restore(d)
        if not out["ok"]:
            out["error"] = "No hay una ubicación anterior a la que volver."
    elif action == "hileras":
        try:
            res = remap_rows(d, list(opts.get("orden") or []), opts.get("rows"))
        except (TypeError, ValueError) as exc:
            out["error"] = str(exc)
        else:
            out.update(ok=True, fit=res["fit"], warnings=res["warnings"], design=T.normalize(d))
    elif action in ("quitar", "corregir"):
        key = _stored_key(d, str(opts.get("key") or ""))
        if key is None:
            out["error"] = "Esa marca no existe en este ensayo."
        else:
            if action == "quitar":
                set_mark(d, key, None)
            else:
                nudge(d, key, float(opts.get("de") or 0), float(opts.get("dn") or 0))
            out["ok"] = True
            if (d.get("gps") or {}).get("fit") and marks(d):        # el ajuste sigue a sus marcas
                r = compute_fit(d, ends, opts.get("mode") or "")
                if r:
                    out["fit"] = r
                    out["warnings"] = fit_warnings(r) + [w["text"] for w in r.get("marks_warn") or []]
                    if not r.get("al_reves"):
                        if not can_restore(d):
                            remember(d)
                        apply(d, r)
                        d["gps"].pop("fit_off", None)
            out["design"] = T.normalize(d)
    elif action in ("calcular", "ajustar"):
        r = compute_fit(d, ends, opts.get("mode") or "")
        if not r:
            out["error"] = "Faltan marcas GPS para ajustar este ensayo."
        else:
            out.update(ok=True, fit=r, warnings=fit_warnings(r) + [w["text"] for w in r.get("marks_warn") or []])
            if action == "ajustar":
                if not (opts.get("again") and can_restore(d)):
                    remember(d)
                apply(d, r)
                d["gps"].pop("fit_off", None)
                out["design"] = T.normalize(d)
    else:
        out["error"] = f"Acción desconocida: {action}"
    out["can_restore"], out["full"] = can_restore(out["design"]), is_full(out["design"])
    return json.dumps(out, ensure_ascii=False)
