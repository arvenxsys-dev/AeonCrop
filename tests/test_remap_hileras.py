"""Mover, agregar o quitar hileras del diseño: las marcas GPS y todo lo indexado por hilera las sigue."""
import json
import math

import pytest

import gps_fit as G
import trial_design as T

LAT, LON = -39.8, -73.2


def _diseno(n=4):
    d = T.new_design("Orden", rows=n)
    for i, r in enumerate(d["rows"]):
        r["name"] = f"Hilera {100 + i}"
        r["items"] = [{"t": "plot", "code": "A", "rep": 0, "holes": 60 + i * 5, "plants": 60 + i * 5},
                      {"t": "plot", "code": "B", "rep": 0, "holes": 40, "plants": 40}]
    d["treatments"] = [{"code": "A"}, {"code": "B"}]
    d = T.normalize(d)
    d["geo"] = {"lat": LAT, "lon": LON, "bearing": 10.0, "side": 1}
    return d


def _marcas(d, verdad, filas):
    """Marca inicio, fin y el límite A/B de las filas dadas, donde están de verdad."""
    for t in G.targets(d, plots=True):
        if t["row"] in filas:
            la, lo = T.to_latlon(verdad, t["u"] * 1.02, t["v"])
            G.set_mark(d, t["key"], {"lat": la, "lon": lo, "acc": .3, "n": 20})


def _por_nombre(d):
    """{nombre de hilera: {resto de la clave: (lat, lon)}}: las marcas por hilera, sin el índice."""
    out = {}
    for k, m in G.marks(d).items():
        i, _, rest = k.partition(":")
        out.setdefault(d["rows"][int(i)]["name"], {})[rest] = (round(m["lat"], 7), round(m["lon"], 7))
    return out


def _ajustado():
    d = _diseno()
    verdad = dict(d["geo"], lat=LAT + 2 / T.M_LAT)
    _marcas(d, verdad, (0, 1, 3))
    G.remember(d)
    G.apply(d, G.compute_fit(d, {}))
    return T.normalize(d)


def test_mover_una_hilera_lleva_sus_marcas_y_ajustes():
    d = _diseno()
    _marcas(d, d["geo"], (0, 3))                          # sin ajustar: no se reajusta
    d["geo"]["adj"] = [[1, 0, 0, 0], [2, 0, 0, 0], [3, 0, 0, 0], [4, 0, 0, 0]]
    d["geo"]["pw"] = [[[0, 0, 0], [5, .1, 0], [30, 0, 0]], [], [], [[0, 0, 0], [7, .3, 0], [40, 0, 0]]]
    d["field"] = {"predio": "X", "keys": ["a", "b", "c", "d"], "shifts": {"0": 1.5, "3": -2}, "sizes": {"1": .9}}
    d["gps"]["before"] = {"geo": {"lat": LAT, "lon": LON, "bearing": 0, "side": 1,
                                  "adj": [[1, 0, 0, 0], [2, 0, 0, 0], [3, 0, 0, 0], [4, 0, 0, 0]]},
                          "field": {"keys": ["a", "b", "c", "d"], "shifts": {"3": 9}}}
    d["gps"]["rows"] = {"predio": "X", "keys": ["r1", "r2", None, "r4"]}
    antes = _por_nombre(d)
    res = G.remap_rows(d, [3, 0, 1, 2])                    # la última pasa a ser la primera
    assert [r["name"] for r in d["rows"]] == ["Hilera 103", "Hilera 100", "Hilera 101", "Hilera 102"]
    assert _por_nombre(d) == antes and not res["refit"]   # cada marca sigue en su hilera
    assert [a[0] for a in d["geo"]["adj"]] == [4, 1, 2, 3]
    assert d["geo"]["pw"][0][1] == [7, .3, 0] and d["geo"]["pw"][1][1] == [5, .1, 0] and d["geo"]["pw"][2] == []
    assert d["field"]["keys"] == ["d", "a", "b", "c"] and d["field"]["shifts"] == {"0": -2, "1": 1.5}
    assert d["field"]["sizes"] == {"2": .9}
    bf = d["gps"]["before"]
    assert [a[0] for a in bf["geo"]["adj"]] == [4, 1, 2, 3] and bf["field"]["keys"] == ["d", "a", "b", "c"]
    assert bf["field"]["shifts"] == {"0": 9}
    assert d["gps"]["rows"]["keys"] == ["r4", "r1", "r2", None]
    assert T.normalize(d)["geo"]["pw"] == d["geo"]["pw"]          # sigue siendo válido


def test_ajustado_se_reajusta_y_conserva_antes():
    d = _ajustado()
    antes, bf = _por_nombre(d), json.loads(json.dumps(d["gps"]["before"]))
    res = G.remap_rows(d, [3, 0, 1, 2])
    assert res["refit"] and not res["warnings"] and _por_nombre(d) == antes
    assert d["gps"]["before"]["geo"]["lat"] == bf["geo"]["lat"] and G.can_restore(d)


def test_las_marcas_siguen_calzando_despues_de_reordenar():
    """El ajuste siguiente deja cada hilera donde se marcó (antes quedaba corrido una hilera)."""
    d = _ajustado()
    G.remap_rows(d, [1, 0, 2, 3])
    d = T.normalize(d)
    for k, m in G.marks(d).items():
        t = G._target_map(d, plots=True)[k]
        p = T.to_latlon(d["geo"], *T.warp(d["geo"], t["row"], t["u"], t["v"]))
        assert G.distance_m(*p, m["lat"], m["lon"]) < .8, k


def test_agregar_quitar_y_duplicar():
    d = _ajustado()
    antes = _por_nombre(d)
    nueva = {"name": "Hilera nueva", "items": [{"t": "plot", "code": "A", "rep": 0, "holes": 50, "plants": 50}]}
    dup = json.loads(json.dumps(d["rows"][0]))
    rows = [d["rows"][0], dup, nueva, d["rows"][1], d["rows"][3]]          # quitada la 2
    G.remap_rows(d, [0, 0, None, 1, 3], rows=rows)
    assert [r["name"] for r in d["rows"]] == ["Hilera 100", "Hilera 100", "Hilera nueva", "Hilera 101", "Hilera 103"]
    filas = {int(k.split(":")[0]) for k in G.marks(d)}
    assert filas == {0, 3, 4}                               # la duplicada y la nueva, sin marcas
    assert {n: v for n, v in _por_nombre(d).items()} == {n: v for n, v in antes.items() if n != "Hilera 102"}
    assert len(d["geo"]["adj"]) == 5 and len(T.normalize(d)["geo"]["adj"]) == 5


def test_sin_ajuste_no_se_mueve_nada_y_errores():
    d = _diseno()
    _marcas(d, d["geo"], (0,))
    geo = json.loads(json.dumps(d["geo"]))
    res = G.remap_rows(d, [1, 0, 2, 3])
    assert not res["refit"] and res["fit"] is None and d["geo"] == geo
    assert {int(k.split(":")[0]) for k in G.marks(d)} == {1}
    with pytest.raises(ValueError):
        G.remap_rows(_diseno(), [0, 9])
    with pytest.raises(ValueError):
        G.remap_rows(_diseno(), [0, 1], rows=[{}])


def test_si_no_se_puede_reajustar_queda_igual_y_avisa():
    d = _diseno()
    verdad = dict(d["geo"], side=-1)                          # marcas que dejan la Hilera 1 al este
    for t in G.targets(d):
        if t["row"] in (0, 3):
            la, lo = T.to_latlon(verdad, t["u"], t["v"])
            G.set_mark(d, t["key"], {"lat": la, "lon": lo, "acc": .3, "n": 20})
    d["gps"]["fit"] = {"rms": 0, "solved": [], "t": "x"}     # estaba ajustado
    geo = json.loads(json.dumps(d["geo"]))
    res = G.remap_rows(d, [0, 1, 2, 3])
    assert not res["refit"] and "quedó como estaba" in res["warnings"][0] and d["geo"] == geo


def test_por_fit_json():
    d = _ajustado()
    antes = _por_nombre(d)
    r = json.loads(G.fit_json(json.dumps(d), "hileras", json.dumps({"orden": [2, 3, 0, 1]})))
    assert r["ok"] and r["can_restore"] and _por_nombre(r["design"]) == antes
    assert [x["name"] for x in r["design"]["rows"]] == ["Hilera 102", "Hilera 103", "Hilera 100", "Hilera 101"]
    malo = json.loads(G.fit_json(json.dumps(d), "hileras", json.dumps({"orden": [7]})))
    assert not malo["ok"] and "no existe" in malo["error"]
    vu = json.loads(G.fit_json(json.dumps(r["design"]), "volver"))
    assert vu["ok"] and math.isclose(vu["design"]["geo"]["lat"], LAT)


def test_un_diseno_sin_gps_no_queda_con_gps():
    import gps_fit
    import trial_design
    d = trial_design.new_design("Sin GPS", rows=2)
    d.pop("gps", None)
    gps_fit.remap_rows(d, [1, 0, None])
    assert not d.get("gps") and len(d["rows"]) == 3
