"""Recorrido por tratamientos: qué límite toca, la marca en movimiento y cuánto corrigió el ajuste."""
import json
import math
import os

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


def test_la_marca_guarda_el_toque_y_las_lecturas_de_alrededor():
    d = _d()
    nxt = W.next_target(d, 0, {})
    fx = _fixes(d, 100.0, n=8) + [(a, b, c, 101.0 + i) for i, (a, b, c, _t) in enumerate(_fixes(d, 100.0, n=3))]
    m = W.mark_from(d, nxt["key"], fx, 100.0)
    assert m["tap"] == 100.0 and 0 < len(m["fx"]) <= W.ANTES and all(f[0] <= 100.0 for f in m["fx"])
    assert W.add_after(d, nxt["key"], 100.0, fx)
    assert len(G.marks(d)[nxt["key"]]["fx"]) > len(m["fx"]) - 1
    assert not W.add_after(d, nxt["key"], 99.0, fx)                  # otra marca: no se toca
    json.dumps(d["gps"])                                             # se guarda en el diseño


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
    assert abs(m - 10) < .2 and W.arrow(br) == "↑"
    m, br = W.guide((lat, lon + 10 / (T.M_LAT * math.cos(math.radians(lat)))), pt)   # 10 m al este: hay que ir al oeste
    assert W.arrow(br) == "←"
    assert W.predicted(None, t) is None


def test_hilera_pendiente_y_ajuste_con_marcas_de_parcela():
    d = _d()
    assert W.first_row_pending(d, {}) == 0
    # marca todos los límites de la hilera 0, corridos 1,5 m a lo largo (el diseño real mide más)
    for t in W.row_targets(d, 0):
        lat, lon = T.to_latlon(d["geo"], t["u"] * 1.03, 0)
        G.set_mark(d, t["key"], {"lat": lat, "lon": lon, "acc": 1.0, "n": 20})
    assert W.first_row_pending(d, G.marks(d)) == 1
    r = G.fit_rows(d)
    assert r and r["geo"]
    rows = W.moved(d, r["geo"])
    assert rows and all(x["movido"] >= 0 and x["medido"] >= 0 for x in rows)
    txt = W.moved_text(rows)
    assert "límite" in txt and "m" in txt
    assert W.moved_text([]) == ""


def test_confianza_segun_la_precision():
    assert W.trust(1.0) > W.trust(4.0) > W.trust(10.0) > 0
    assert abs(W.trust(4.0) - 0.12) < .02                              # ±4 m del teléfono: ~12 %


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


def test_en_movimiento_la_marca_se_ubica_en_el_instante_del_toque():
    """Caminando a 1,5 m/s el promedio de 3 s queda ~2 m atrás; con las lecturas de después se corrige."""
    d = _d()
    nxt = W.next_target(d, 0, {})
    fx = []
    for i in range(-8, 5):                                           # una lectura por segundo, 10 s: u = 20 + 1,5·t
        la, lo = T.to_latlon(d["geo"], 20 + 1.5 * i, 0)
        fx.append((la, lo, 3.0, 100.0 + i))
    antes = [f for f in fx if f[3] <= 100.0]
    W.mark_from(d, nxt["key"], antes, 100.0)
    quieta = G.marks(d)[nxt["key"]]
    real = T.to_latlon(d["geo"], 20, 0)
    e0 = G.distance_m(quieta["lat"], quieta["lon"], *real)
    assert W.add_after(d, nxt["key"], 100.0, fx)
    m = G.marks(d)[nxt["key"]]
    assert m.get("mov") and G.distance_m(m["lat"], m["lon"], *real) < e0


def test_resumen_de_lo_que_corrio_el_ajuste_y_marcas_tal_cual():
    d = _d()
    for t in W.row_targets(d, 0):
        la, lo = T.to_latlon(d["geo"], t["u"] + (0.8 if t["end"] == "plot" else 0), t["v"])
        G.set_mark(d, t["key"], {"lat": la, "lon": lo, "acc": 3.0, "n": 10})
    r = G.fit_rows(d)
    txt = W.pieces_text(r)
    assert "límite" in txt and "precisión" in txt
    G.set_full(d, True)
    r2 = G.fit_rows(d)
    assert G.is_full(d) and "tal cual" in W.pieces_text(r2)
    G.set_full(d, False)
    assert not G.is_full(d)


def test_al_completar_la_hilera_sigue_la_vecina():
    d = _d()
    for t in W.row_targets(d, 0):
        G.set_mark(d, t["key"], {"lat": LAT, "lon": LON, "acc": 1.0, "n": 5})
    assert W.advance_row(d, 0, G.marks(d)) == 1
    assert W.advance_row(d, 1, G.marks(d)) == 1
