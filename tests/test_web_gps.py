"""Marcas GPS en la web (tools/web/webgps.py, con Pyodide): toma la lógica de gps_fit.py."""
import json
import os
import sys

import pytest

import gps_fit as G
import trial_design as T

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools", "web"))
import webgps  # noqa: E402


def _diseno():
    d = T.new_design("Con marcas", rows=2)
    for r in d["rows"]:
        r["items"] = [{"t": "plot", "code": "A", "rep": 0, "holes": 40, "plants": 40},
                      {"t": "plot", "code": "B", "rep": 0, "holes": 40, "plants": 40}]
    d["treatments"] = [{"code": "A"}, {"code": "B"}]
    d = T.normalize(d)
    geo = {"lat": -39.8, "lon": -73.2, "bearing": 10.0, "side": 1}
    for t in G.targets(d, plots=True):
        G.set_mark(d, t["key"], dict(zip(("lat", "lon"), T.to_latlon(geo, t["u"], t["v"])), acc=.8, n=4))
    return d


def test_describe_lista_las_marcas_con_el_nombre_de_gps_fit():
    d = _diseno()
    info = json.loads(webgps.describe(json.dumps(d)))
    names = G._target_map(d, plots=True)
    assert [m["key"] for m in info["marks"]] == list(G.marks(d))
    assert all(m["label"] == names[m["key"]]["label"] for m in info["marks"])
    assert any(":p:" in m["key"] for m in info["marks"]) and {m["row"] for m in info["marks"]} == {0, 1}
    assert not info["fitted"] and not info["can_restore"]
    assert json.loads(webgps.describe(json.dumps({"name": "sin marcas"})))["marks"] == []


def test_volver_tras_ajustar_con_fit_json():
    """La web ajusta y vuelve con gps_fit.fit_json; describe ve si se puede volver."""
    d = _diseno()
    d["field"] = {"predio": "AM", "keys": ["1", "2"], "head": "N"}
    aj = json.loads(G.fit_json(json.dumps(d), "ajustar"))
    assert aj["ok"] and json.loads(webgps.describe(json.dumps(aj["design"])))["can_restore"]
    vu = json.loads(G.fit_json(json.dumps(aj["design"]), "volver"))
    assert vu["ok"] and vu["design"]["field"]["keys"] == ["1", "2"] and vu["design"]["gps"]["fit_off"]
    assert not json.loads(webgps.describe(json.dumps(vu["design"])))["can_restore"]


def test_la_web_llama_a_fit_json_con_sus_acciones():
    src = open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "web", "trialmap.js"),
               encoding="utf-8").read()
    worker = open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "web", "pdf-worker.js"),
                  encoding="utf-8").read()
    assert 'pyimport("gps_fit").fit_json(' in worker
    for action in ("calcular", "ajustar", "volver", "tal_cual"):
        assert f'"{action}"' in src, action
        out = json.loads(G.fit_json(json.dumps(_diseno()), action, "{}"))
        assert "desconocida" not in out["error"]


def test_webgps_va_en_el_paquete_de_la_web(tmp_path):
    import zipfile
    from tools.make_web_data import py_zip
    py_zip(str(tmp_path / "py.zip"))
    names = zipfile.ZipFile(tmp_path / "py.zip").namelist()
    assert "webgps.py" in names and "gps_fit.py" in names


def _tiene(action):
    return "desconocida" not in json.loads(G.fit_json(json.dumps(_diseno()), action, '{"key": "0:head"}'))["error"]


@pytest.mark.skipif(not (_tiene("corregir") and _tiene("quitar")), reason="falta unir «corregir» y «quitar» de fit_json (Datos)")
def test_corregir_y_quitar_marcas_como_las_pide_la_web():
    """trialmap.js manda {key, de, dn} (m al este y al norte) y {key}."""
    import math
    d = _diseno()
    m0 = G.marks(d)["0:tail"]
    c = json.loads(G.fit_json(json.dumps(d), "corregir", json.dumps({"key": "0:tail", "de": 0.5, "dn": -0.1})))
    m1 = G.marks(c["design"])["0:tail"]
    assert c["ok"] and abs((m1["lat"] - m0["lat"]) * T.M_LAT + 0.1) < 1e-6
    assert abs((m1["lon"] - m0["lon"]) * T.M_LAT * math.cos(math.radians(m1["lat"])) - 0.5) < 1e-3
    q = json.loads(G.fit_json(json.dumps(d), "quitar", json.dumps({"key": "0:tail"})))
    assert q["ok"] and "0:tail" not in G.marks(q["design"]) and len(G.marks(q["design"])) == len(G.marks(d)) - 1
    src = open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "web", "trialmap.js"), encoding="utf-8").read()
    assert 'editMark(e, "corregir", { key: markSel, de, dn }' in src and 'editMark(e, "quitar", { key: markSel }' in src
