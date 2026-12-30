"""Hileras reales de un ensayo ubicado con GPS (gps.rows): sugerencia por cercanía y plantas de
una parcela sin «field»."""
import copy
import math

import field_link as F
import gps_fit
import trial_design as T

LAT, LON = -40.0, -73.0
M = T.M_LAT
PLAN = {"geo": {"kx": M * math.cos(math.radians(LAT)), "ky": M,
                "x0": LON * M * math.cos(math.radians(LAT)), "y0": LAT * M}}   # (LAT, LON) = (0, 0) del plano


def latlon(x, y):
    g = PLAN["geo"]
    return (y + g["y0"]) / g["ky"], (x + g["x0"]) / g["kx"]


def field(gap=3.0, n=6):
    """Hileras norte-sur de 0 a 100 m, la 1 en x = 0 y cada `gap` metros hacia el este."""
    return [{"key": f"k{i + 1}", "n": i + 1, "x0": i * gap, "y0": 0.0, "x1": i * gap, "y1": 100.0, "L": 100.0}
            for i in range(n)]


def design(n=3, x=3.0, y=10.0):
    """n hileras de 20 plantas a 0,5 m (10 m), hacia el norte desde (x, y) del plano, 3 m entre hileras."""
    d = T.new_design("Prueba", rows=n)
    d["spacing"], d["row_gap"] = 0.5, 3.0
    for r in d["rows"]:
        r["items"] = [{"t": "plot", "code": "A", "rep": 0, "plants": 10, "holes": 10},
                      {"t": "plot", "code": "B", "rep": 0, "plants": 10, "holes": 10}]
    d = T.normalize(d)
    lat, lon = latlon(x, y)
    d["geo"] = {"lat": lat, "lon": lon, "bearing": 0.0, "side": 1}     # cabecera de la Hilera 1
    return d


def test_sugiere_la_mas_cercana_sin_repetir():
    s = F.suggest_gps_rows(design(), PLAN, field())
    assert [r["key"] for r in s] == ["k2", "k3", "k4"]
    assert all(r["dist"] < .05 for r in s)


def test_lejos_queda_en_null_con_la_mas_cercana_igual():
    s = F.suggest_gps_rows(design(x=4.6), PLAN, field())        # 1,4 m de la siguiente: todavía sirve
    assert [r["key"] for r in s] == ["k3", "k4", "k5"]
    s = F.suggest_gps_rows(design(), PLAN, field(gap=6.0))      # reales cada 6 m: la del medio calza
    assert [r["key"] for r in s] == [None, "k2", None]
    assert s[0]["near_dist"] == 3.0 and s[0]["dist"] is None
    s = F.suggest_gps_rows(design(x=30.0), PLAN, field())       # fuera del cuartel
    assert [r["key"] for r in s] == [None, None, None]
    assert s[0]["near"] == "k6" and s[0]["near_dist"] > 9


def test_no_repite_una_hilera():
    d = design()
    d["row_gap"] = 0.5                                          # las tres caen sobre k2 o muy cerca
    d["geo"]["k"] = 1.0
    s = F.suggest_gps_rows(d, PLAN, field())
    keys = [r["key"] for r in s if r["key"]]
    assert len(keys) == len(set(keys))


def test_ocultas_no_se_ofrecen():
    rows = field()
    rows[1]["hidden"] = True
    s = F.suggest_gps_rows(design(), PLAN, rows)
    assert s[0]["key"] is None and s[1]["key"] == "k3"


def test_guardar_y_largo_que_no_calza():
    d = design()
    assert F.gps_rows(d) is None
    F.set_gps_rows(d, "XX", ["k2", None, "k4"])
    assert F.gps_rows(d) == {"predio": "XX", "keys": ["k2", None, "k4"]}
    d["rows"].append(copy.deepcopy(d["rows"][0]))               # otra versión agregó una hilera sin remap
    assert F.gps_rows(d) is None
    try:
        F.set_gps_rows(d, "XX", ["k2"])
        assert False
    except ValueError:
        pass
    d["rows"].pop()
    F.set_gps_rows(d, "XX", [None, None, None])
    assert "gps" not in d                                       # sin GPS no queda un «gps» vacío
    F.set_gps_rows(d, "XX", [None, None, None])
    assert "gps" not in d
    d["gps"] = {"marks": [{"key": "0:head"}]}
    F.set_gps_rows(d, "XX", ["k2", None, None])
    F.set_gps_rows(d, "XX", [None, None, None])
    assert d["gps"] == {"marks": [{"key": "0:head"}]}


def test_plantas_de_una_parcela_con_gps_rows():
    d = design()
    F.set_gps_rows(d, "XX", ["k2", "k3", "k4"])
    rbk = {r["key"]: r for r in field()}
    fp = [sh for sh in T.footprint(d) if sh["row"] == 1 and sh.get("code") == "B"][0]
    key, lo, hi = F.plot_range(d, rbk, 1, fp["a"], fp["b"], PLAN)
    assert key == "k3"
    assert abs(lo - 15.0) < .05 and abs(hi - 20.0) < .05        # desde el sur: empieza en y = 10
    assert F.plot_range(d, rbk, 1, 0, 5) is None                # sin plano no se sabe
    d["gps"]["rows"]["keys"][1] = None
    assert F.plot_range(d, rbk, 1, 0, 5, PLAN) is None


def test_con_field_manda_field():
    d = design()
    F.set_gps_rows(d, "XX", ["k2", "k3", "k4"])
    d["field"] = {"predio": "XX", "keys": ["k4", "k5", "k6"], "head": "S"}
    rbk = {r["key"]: r for r in field()}
    assert F.plot_range(d, rbk, 0, 0, 5, PLAN)[0] == "k4"


def test_mover_hileras_las_lleva():
    d = design()
    F.set_gps_rows(d, "XX", ["k2", "k3", "k4"])
    gps_fit.remap_rows(d, [2, 0, 1])
    assert F.gps_rows(d)["keys"] == ["k4", "k2", "k3"]
    gps_fit.remap_rows(d, [0, 0, 1, 2])                          # duplicar la primera: la copia sin hilera real
    assert F.gps_rows(d)["keys"] == ["k4", None, "k2", "k3"]


def test_json_para_la_web():
    import json
    out = json.loads(F.gps_rows_json(json.dumps({"design": design(), "plan": PLAN, "rows": field()})))
    assert [r["key"] for r in out] == ["k2", "k3", "k4"]


def test_version_anterior_lo_ignora():
    d = design()
    F.set_gps_rows(d, "XX", ["k2", "k3", "k4"])
    T.footprint_geo(T.normalize(d))
    json_ok = T.footprint_json(__import__("json").dumps(d))
    assert "shapes" in json_ok
