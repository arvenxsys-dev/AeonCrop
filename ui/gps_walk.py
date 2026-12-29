"""
ui/gps_walk.py
==============
Recorrido por tratamientos (Seguimiento GPS): ir avanzando por una hilera, a pie o en la máquina, y
marcar con un toque dónde empieza y termina cada parcela. La pantalla propone el siguiente límite y
lo va guiando; aquí está lo que no es pantalla (y se prueba sin Kivy):

* qué límites tiene una hilera y cuál toca marcar ahora (`next_target`),
* la marca que sale de las últimas lecturas del GPS (`mark_from`), con la hora exacta del toque y las
  lecturas de alrededor, que Datos usa para ubicar la marca en el instante del toque (el teléfono
  informa la posición con atraso y, en movimiento, 3 s de promedio la dejan ~2 m atrás),
* cuánto corrigió el ajuste a cada límite (`moved`).

Las marcas se guardan con gps_fit.set_mark como las de cabecera y pie: una por punto, aunque el fin de
una parcela sea el inicio de la siguiente. Una marca tomada en movimiento tiene más error que una
quieta; el ajuste la pondera por su precisión (gps_fit.PIECE_S).
"""
from __future__ import annotations

import gps_fit as G
import trial_design as T

NEAR_M = 6.0         # a esta distancia del punto propuesto, el teléfono vibra una vez («ya casi»)
WINDOW_S = 3.0       # una marca promedia las lecturas de estos últimos segundos (en movimiento no se puede esperar 30 s)
KEEP_S = 25.0        # lecturas recientes que se guardan
ANTES, DESPUES = 4, 4          # lecturas de alrededor del toque que se guardan en la marca (peso de la base: ~100 B c/u)
DESPUES_S = 5.0                # las de después: las que lleguen en estos segundos


# ------------------------------------------------------------------ qué límite toca
def row_targets(d: dict, row: int) -> list[dict]:
    """Los límites de una hilera, de la cabecera al pie: cabecera, inicio y fin de cada parcela, pie."""
    return [t for t in G.targets(d, plots=True) if t["row"] == row]


def keys_of(t: dict) -> list[str]:
    """Las claves de un punto (el fin de una parcela y el inicio de la siguiente son un solo punto)."""
    return [t["key"], *t.get("also", [])]


def is_marked(ms: dict, t: dict) -> bool:
    return any(k in ms for k in keys_of(t))


def next_target(d: dict, row: int, ms: dict, skipped=()) -> dict | None:
    """El siguiente límite sin marcar de la hilera (en el orden en que se recorre), o None."""
    if not skipped:                      # el orden lo da Datos: en el sentido en que se avanza, de ida y vuelta
        g = G.next_target(d, ms, row)
        if g and g["row"] == row:
            return g
    return next((t for t in row_targets(d, row) if not is_marked(ms, t) and t["key"] not in skipped), None)


def advance_row(d: dict, row: int, ms: dict, skipped=()) -> int:
    """La hilera en que seguir: la misma mientras le quede algo; al completarla, la vecina que propone Datos."""
    if next_target(d, row, ms, skipped):
        return row
    g = G.next_target(d, ms)
    return g["row"] if g else row


def progress(d: dict, row: int, ms: dict) -> tuple[int, int]:
    """(marcados, total) de la hilera."""
    ts = row_targets(d, row)
    return sum(is_marked(ms, t) for t in ts), len(ts)


def first_row_pending(d: dict, ms: dict, skipped=()) -> int:
    """La primera hilera con algún límite por marcar (o la primera, si todo está marcado)."""
    n = len(d.get("rows") or [])
    return next((i for i in range(n) if next_target(d, i, ms, skipped)), 0)


def label(t: dict) -> str:
    """«Inicio de T2 · Rep. 3 · Hilera 669»."""
    return t["label"]


# ------------------------------------------------------------------ guiar
def predicted(geo: dict | None, t: dict):
    """(lat, lon) donde debería estar el límite según la ubicación del ensayo (con su ajuste por tramos)."""
    if not geo:
        return None
    return T.to_latlon(geo, *T.warp(geo, t["row"], t["u"], t["v"]))


def guide(me: tuple, point: tuple) -> tuple[float, float]:
    """(metros, rumbo en grados) desde mi posición al punto."""
    return G.distance_m(me[0], me[1], *point), G.bearing_deg(me[0], me[1], *point)


ARROWS = "↑↗→↘↓↙←↖"


def arrow(bearing: float) -> str:
    return ARROWS[int((bearing + 22.5) % 360 // 45)]


# ------------------------------------------------------------------ la marca
def recent_window(fixes: list, now: float, secs: float = WINDOW_S) -> list:
    """Las lecturas [(lat, lon, precisión, t)] de los últimos `secs` segundos."""
    return [f for f in fixes if 0 <= now - f[3] <= secs]


def _fx(f) -> list:
    return [round(f[3], 2), round(f[0], 7), round(f[1], 7), round(float(f[2]), 2)]


def mark_from(d: dict, key: str, fixes: list, tap: float) -> dict | None:
    """Guarda la marca `key` con las lecturas de los últimos segundos y devuelve la marca guardada.
    Además de lo de siempre lleva «tap» (hora exacta del toque, segundos epoch) y «fx» (lecturas de
    alrededor: [t, lat, lon, precisión]), para ubicarla en el instante del toque. None sin lecturas."""
    mine = recent_window(fixes, tap)
    avg = G.average(mine)
    if not avg:
        return None
    G.set_mark(d, key, avg)
    m = G.marks(d)[key]
    m["tap"] = round(tap, 3)
    m["fx"] = [_fx(f) for f in sorted(fixes, key=lambda f: f[3]) if f[3] <= tap][-ANTES:]
    return m


def add_after(d: dict, key: str, tap: float, fixes: list) -> bool:
    """Suma a la marca las lecturas que llegaron después del toque (si sigue siendo la misma marca)."""
    m = G.marks(d).get(key)
    if not m or m.get("tap") != round(tap, 3):
        return False
    after = [f for f in sorted(fixes, key=lambda f: f[3]) if tap < f[3] <= tap + DESPUES_S][:DESPUES]
    if not after:
        return False
    m["fx"] = list(m.get("fx") or []) + [_fx(f) for f in after]
    # con lecturas a los dos lados del toque, la posición en ese instante (no el promedio, que en movimiento queda atrás)
    mov = G.average_moving(fixes, tap)
    if mov:
        m.update(lat=round(mov["lat"], 8), lon=round(mov["lon"], 8), acc=mov.get("acc", m.get("acc")), n=mov.get("n", m.get("n")))
        m["mov"] = True
    return True


def remove_mark(d: dict, t: dict) -> bool:
    """Quita la marca de un punto (por cualquiera de sus claves). True si había."""
    hit = [k for k in keys_of(t) if k in G.marks(d)]
    for k in hit:
        G.set_mark(d, k, None)
    return bool(hit)


# ------------------------------------------------------------------ cuánto corrigió el ajuste
def trust(acc: float) -> float:
    """Qué fracción de lo medido usa el ajuste de una marca de precisión ±acc (gps_fit.PIECE_S)."""
    return G.PIECE_S ** 2 / (G.PIECE_S ** 2 + float(acc or 3) ** 2)


def moved(d: dict, geo: dict, ms: dict | None = None) -> list[dict]:
    """Por cada límite de parcela marcado: cuánto se alejó lo medido del diseño («medido», m) y cuánto
    lo corrió el ajuste («movido», m), con `geo` (con su ajuste por tramos) frente al mismo sin él."""
    d = T.normalize(d)
    ms = ms if ms is not None else G.marks(d)
    lin = dict(geo)
    lin.pop("pw", None)
    out = []
    for t in G.targets(d, plots=True):
        if t["end"] != "plot":
            continue
        k = next((k for k in keys_of(t) if k in ms), None)
        if k is None:
            continue
        before, after = predicted(lin, t), predicted(geo, t)
        out.append({"key": t["key"], "label": t["label"], "acc": ms[k].get("acc"),
                    "medido": G.distance_m(ms[k]["lat"], ms[k]["lon"], *before),
                    "movido": G.distance_m(*before, *after)})
    return out


def pieces_text(r: dict) -> str:
    """Resumen de fit_rows()["pieces"]: cuántos metros pedían correr las marcas y cuántos se corrieron."""
    ps = [p for p in (r.get("pieces") or []) if p.get("used", True)]
    if not ps:
        return ""
    f = lambda v: f"{v:.1f}".replace(".", ",")          # noqa: E731
    n = len(ps)
    pid = sum(abs(p["asked"]) for p in ps) / n
    apl = sum(abs(p["applied"]) for p in ps) / n
    mx = max(abs(p["applied"]) for p in ps)
    modo = ("«tal cual»: se usó todo lo medido" if r.get("pieces_full")
            else "según la precisión de cada marca (por prudencia, el GPS del teléfono se equivoca más que el diseño)")
    return (f"{n} límite{'s' if n != 1 else ''} de parcela: las marcas pedían correr {f(pid)} m en promedio y se corrieron "
            f"{f(apl)} m (máx. {f(mx)} m), {modo}.")


def moved_text(rows: list[dict]) -> str:
    """Resumen para mostrar: «14 límites de parcela: el ajuste los corrió 0,4 m en promedio (máx. 0,9 m)…»."""
    if not rows:
        return ""
    mv = [r["movido"] for r in rows]
    md = [r["medido"] for r in rows]
    f = lambda v: f"{v:.1f}".replace(".", ",")          # noqa: E731
    n = len(rows)
    acc = sorted(float(r["acc"] or 3) for r in rows)[n // 2]
    return (f"{n} límite{'s' if n != 1 else ''} de parcela: lo medido se alejó del diseño {f(sum(md) / n)} m en "
            f"promedio y el ajuste los corrió {f(sum(mv) / n)} m (máx. {f(max(mv))} m). Con ±{f(acc)} m de "
            f"precisión se usa el {round(trust(acc) * 100)} % de lo medido, por prudencia.")
