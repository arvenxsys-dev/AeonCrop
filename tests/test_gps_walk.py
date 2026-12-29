"""Recorrido por tratamientos: qué límite toca, la marca en movimiento y cuánto corrigió el ajuste."""
import json
import math
import os
import random

import gps_fit as G
import trial_design as T
from ui import gps_walk as W

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LAT, LON = -36.5, -72.1


def _d():
    d = T.normalize(json.load(open(os.path.join(ROOT, "assets", "disenos", "CANAS.json"))))
    d["geo"] = dict(T.default_geo(d, LAT, LON), bearing=0, side=T.default_side(d, 0))
    return d


def _fixes(d, t, row=0, u=10.0, n=6, acc=3.0, dt=0.5):
    lat, lon = T.to_latlon(d["geo"], u, row * d["row_gap"])
    return [(lat, lon, acc, t - i * dt) for i in range(n)]


def test_los_limites_de_una_hilera_van_de_la_cabecera_al_pie():
    d = _d()
    ts = W.row_targets(d, 0)
    assert ts[0]["end"] == "head" and ts[-1]["end"] == "tail" and len(ts) > 2
    us = [t["u"] for t in ts]
    assert us == sorted(us)


def test_marcar_avanza_al_siguiente_y_el_fin_de_una_parcela_es_inicio_de_la_siguiente():
    d = _d()
    ms, vistos = {}, []
    for _ in range(80):
        nxt = W.next_target(d, 0, ms)
        if not nxt:
            break
        vistos.append(nxt)
        assert W.mark_from(d, nxt["key"], _fixes(d, 100.0), 100.0)
        ms = G.marks(d)
    assert not W.next_target(d, 0, ms)
    assert W.progress(d, 0, ms) == (len(vistos), len(vistos)) == (len(W.row_targets(d, 0)),) * 2
    # un punto compartido cuenta una vez, pero se reconoce por cualquiera de sus claves
    comp = [t for t in vistos if t.get("also")]
    assert comp and all(W.is_marked(ms, {"key": "x", "also": [k]}) for t in comp for k in [t["key"]])


def test_saltar_y_deshacer():
    d = _d()
    ms = G.marks(d)
    a = W.next_target(d, 0, ms)
    b = W.next_target(d, 0, ms, skipped={a["key"]})
    assert b and b["key"] != a["key"]
    W.mark_from(d, b["key"], _fixes(d, 50.0), 50.0)
    assert W.is_marked(G.marks(d), b)
    assert W.remove_mark(d, b) and not W.is_marked(G.marks(d), b)
    assert not W.remove_mark(d, b)



def test_sin_lecturas_no_hay_marca():
    d = _d()
    nxt = W.next_target(d, 0, {})
    assert W.mark_from(d, nxt["key"], [], 10.0) is None
    assert W.mark_from(d, nxt["key"], _fixes(d, 1.0), 100.0) is None   # todas son viejas
    assert not G.marks(d)


def test_guiar_hacia_el_punto_propuesto():
    d = _d()
    t = W.row_targets(d, 0)[2]
    pt = W.predicted(d["geo"], t)
    lat, lon = pt
    m, br = W.guide((lat - 10 / T.M_LAT, lon), pt)                    # 10 m al sur del punto
    assert abs(m - 10) < .2 and W.rumbo(br) == "norte"
    m, br = W.guide((lat, lon + 10 / (T.M_LAT * math.cos(math.radians(lat)))), pt)   # 10 m al este: hay que ir al oeste
    assert W.rumbo(br) == "oeste"
    assert W.predicted(None, t) is None



def test_los_avisos_en_terreno_siguen_los_limites_ajustados():
    """Con marcas de parcela el dibujo (y por tanto las zonas de los avisos) cambia de largo por tramos."""
    from ui import zone_alerts as Z
    d = _d()
    for t in W.row_targets(d, 0):
        la, lo = T.to_latlon(d["geo"], t["u"] * (1.0 if t["u"] < 30 else 1.12), t["v"])   # lo de más allá de 30 m es más largo
        G.set_mark(d, t["key"], {"lat": la, "lon": lo, "acc": 0.5, "n": 40})
    r = G.fit_rows(d)
    assert r and r["geo"].get("pw"), "el ajuste debe traer los tramos"
    kx = T.M_LAT * math.cos(math.radians(LAT))
    xy = lambda lat, lon: ((lon - LON) * kx, (lat - LAT) * T.M_LAT)          # noqa: E731
    antes = [(sh, [xy(*p) for p in sh["poly"]]) for sh in T.footprint_geo(d, d["geo"])]
    despues = [(sh, [xy(*p) for p in sh["poly"]]) for sh in T.footprint_geo(d, r["geo"])]
    assert [p for _s, p in antes] != [p for _s, p in despues]
    tr = Z.ZoneTracker(despues, d)
    assert tr.nombre is not None




def test_al_completar_la_hilera_sigue_la_vecina():
    d = _d()
    for t in W.row_targets(d, 0):
        G.set_mark(d, t["key"], {"lat": LAT, "lon": LON, "acc": 1.0, "n": 5})
    assert W.advance_row(d, 0, G.marks(d)) == 1
    assert W.advance_row(d, 1, G.marks(d)) == 1


def test_la_marca_en_movimiento_se_ubica_en_el_toque_y_no_guarda_lecturas_sueltas():
    d = _d()
    nxt = W.next_target(d, 0, {})
    fx = [(*T.to_latlon(d["geo"], 20 + 1.5 * i, 0), 3.0, 100.0 + i) for i in range(-8, 5)]
    W.mark_from(d, nxt["key"], [f for f in fx if f[3] <= 100.0], 100.0)
    real = T.to_latlon(d["geo"], 20, 0)
    m = G.marks(d)[nxt["key"]]
    e0 = G.distance_m(m["lat"], m["lon"], *real)
    assert W.finish_mark(d, nxt["key"], fx) == "mov"
    m = G.marks(d)[nxt["key"]]
    assert m["mov"] and "fx" not in m and "tap" not in m
    assert G.distance_m(m["lat"], m["lon"], *real) < e0
    assert W.finish_mark(d, nxt["key"], fx) == ""                       # ya está hecha


def test_con_pocas_lecturas_queda_el_promedio_y_se_avisa():
    d = _d()
    nxt = W.next_target(d, 0, {})
    W.mark_from(d, nxt["key"], _fixes(d, 100.0, n=2, dt=0.2), 100.0)
    assert W.finish_mark(d, nxt["key"], _fixes(d, 100.0, n=2, dt=0.2)) == "quieta"
    assert G.marks(d)[nxt["key"]] and "tap" not in G.marks(d)[nxt["key"]]


def test_resumen_de_lo_que_corrio_el_ajuste_y_marcas_tal_cual():
    d = _d()
    for t in W.row_targets(d, 0):
        la, lo = T.to_latlon(d["geo"], t["u"] + (0.8 if t["end"] == "plot" else 0), t["v"])
        G.set_mark(d, t["key"], {"lat": la, "lon": lo, "acc": 3.0, "n": 10})
    r = G.fit_rows(d)
    assert "límite" in W.pieces_text(r) and "precisión" in W.pieces_text(r)
    G.set_full(d, True)
    assert "tal cual" in W.pieces_text(G.fit_rows(d))
    assert W.pieces_text({}) == ""


def test_saltar_respeta_el_sentido_de_avance_y_avanza_a_la_vecina():
    d = _d()
    ts = W.row_targets(d, 0)
    G.set_mark(d, ts[0]["key"], {"lat": LAT, "lon": LON, "acc": 1.0, "n": 5, "t": "2026-01-01T00:00:01"})
    a = W.next_target(d, 0, G.marks(d))
    b = W.next_target(d, 0, G.marks(d), skipped={a["key"]})
    assert a["u"] > ts[0]["u"] and b["u"] > a["u"]
    for t in ts:
        G.set_mark(d, t["key"], {"lat": LAT, "lon": LON, "acc": 1.0, "n": 5})
    assert W.advance_row(d, 0, G.marks(d)) == 1


def test_caminata_de_ida_y_vuelta_por_dos_hileras_con_ruido():
    """Marca cada límite al pasar (1,4 m/s, GPS de ±3 m con ruido) en la hilera 0 de ida y en la 1 de vuelta;
    el ajuste con las marcas acerca los límites dibujados a los reales."""
    rnd = random.Random(7)
    d = _d()
    real = dict(d["geo"], k=1.0)
    d_real = dict(d, geo=real)
    # la realidad: el ensayo está 2 % más largo que el dibujado y 1,5 m más al este
    real = dict(real, k=1.02)
    pos = lambda row, u: T.to_latlon(real, *T.warp(real, row, u, 0.0))           # noqa: E731
    ms, now = {}, 1000.0
    orden = []
    for row in (0, 1):
        ts = W.row_targets(d, row)
        for t in (ts if row == 0 else reversed(ts)):
            orden.append(t)
    marcados = []
    for t in orden:
        nxt = W.next_target(d, t["row"], G.marks(d))
        assert nxt is not None
        t = nxt
        lat0, lon0 = pos(t["row"], t["u"] * 1.0)
        fx = []
        for i in range(-8, 6):
            la, lo = pos(t["row"], t["u"] + 1.4 * i)
            fx.append((la + rnd.gauss(0, 1.2) / T.M_LAT, lo + rnd.gauss(0, 1.2) / (T.M_LAT * math.cos(math.radians(LAT))), 3.0, now + i))
        W.mark_from(d, t["key"], [f for f in fx if f[3] <= now], now)
        W.finish_mark(d, t["key"], fx)
        marcados.append(t)
        now += 30
    ms = G.marks(d)
    assert len(ms) == len({m["key"] for m in marcados})
    r = G.fit_rows(d)
    assert r and r["geo"]

    def error(geo):
        e = []
        for t in marcados:
            if t["end"] == "plot":
                p = T.to_latlon(geo, *T.warp(geo, t["row"], t["u"], t["v"]))
                e.append(G.distance_m(*p, *pos(t["row"], t["u"])))
        return sum(e) / len(e)
    antes = error(d["geo"])
    G.apply(d, r)
    despues = error(d["geo"])
    assert despues < antes and despues < 3.0, (antes, despues)


def test_ida_y_vuelta_con_un_punto_saltado_y_terminar_apenas_marcado_el_ultimo():
    """Se salta un límite, y la última marca se calcula en seco (solo lecturas de antes del toque)."""
    rnd = random.Random(11)
    d = _d()
    real = dict(d["geo"], k=1.02)
    pos = lambda row, u: T.to_latlon(real, *T.warp(real, row, u, 0.0))           # noqa: E731
    kx = T.M_LAT * math.cos(math.radians(LAT))
    skipped, marcados, now = set(), [], 1000.0
    for row in (0, 1):
        saltado = False
        for _ in range(60):
            nxt = W.next_target(d, row, G.marks(d), skipped)
            if not nxt:
                break
            if not saltado and nxt["end"] == "plot" and row == 0:
                skipped.add(nxt["key"])
                saltado = True
                continue
            fx = []
            for i in range(-8, 1 if (row == 1 and nxt["end"] == "tail") else 6):     # el último: sin lecturas de después
                la, lo = pos(row, nxt["u"] + 1.4 * i)
                fx.append((la + rnd.gauss(0, 1.0) / T.M_LAT, lo + rnd.gauss(0, 1.0) / kx, 3.0, now + i))
            W.mark_from(d, nxt["key"], [f for f in fx if f[3] <= now], now)
            assert W.finish_mark(d, nxt["key"], fx) in ("mov", "quieta")
            marcados.append(nxt)
            now += 30
        # hilera 1 se recorre al revés: el sentido lo da G.next_target
    assert skipped and not any(W.is_marked(G.marks(d), {"key": k, "also": []}) for k in skipped)
    r = G.fit_rows(d)
    assert r and r["geo"]
    G.apply(d, r)
    e = [G.distance_m(*T.to_latlon(d["geo"], *T.warp(d["geo"], t["row"], t["u"], t["v"])), *pos(t["row"], t["u"]))
         for t in marcados if t["end"] == "plot"]
    assert e and sum(e) / len(e) < 3.0, e
    assert all("fx" not in m and "tap" not in m for m in G.marks(d).values())

def test_ida_y_vuelta_propone_en_el_sentido_en_que_se_avanza():
    """Se termina la hilera 1 en el pie y se vuelve por la 2: los límites se proponen del pie a la
    cabecera, también si se salta el primero."""
    import trial_design as T
    from ui import gps_walk as W
    d = T.new_design("Ida y vuelta", rows=2)
    plots = [{"t": "plot", "code": c, "rep": 0, "holes": 40, "plants": 40} for c in ("A", "B")]
    borde = {"t": "gap", "kind": "borde", "holes": 10}
    d["rows"] = [{"name": f"Hilera {i}", "items": [dict(borde), *map(dict, plots), dict(borde)]} for i in (1, 2)]
    for salta in (0, 1):
        ms, skip, row, seg = {}, set(), 0, 0
        for r, vuelta in ((0, False), (1, True)):
            ts = sorted(W.row_targets(d, r), key=lambda t: t["u"], reverse=vuelta)
            for n, t in enumerate(ts):
                nxt = W.next_target(d, row, ms, skip)
                assert nxt and nxt["key"] == t["key"], (salta, r, n, nxt and nxt["label"])
                seg += 1
                if r == 1 and n < salta:
                    skip.add(t["key"])
                    continue
                ms[t["key"]] = {"key": t["key"], "t": f"2026-12-29T10:00:{seg:02d}"}
                row = W.advance_row(d, row, ms, skip)
        assert W.next_target(d, row, ms, skip) is None
