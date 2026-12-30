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


@pytest.mark.skipif(not (hasattr(G, "restore") and hasattr(G, "remember")), reason="falta unir restore en gps_fit.py (Datos)")
def test_volver_a_como_estaba_igual_que_la_app():
    d = _diseno()
    d["field"] = {"predio": "AM", "keys": ["1", "2"], "head": "N"}
    G.remember(d)
    r = G.fit_rows(d)
    G.apply(d, r)
    assert json.loads(webgps.describe(json.dumps(d)))["can_restore"]
    back = json.loads(webgps.restore(json.dumps(d)))
    esperado = json.loads(json.dumps(d))
    G.restore(esperado)
    assert back == esperado and back["field"]["keys"] == ["1", "2"] and back["gps"]["fit_off"]
    with pytest.raises(ValueError):
        webgps.restore(json.dumps(back))


def test_webgps_va_en_el_paquete_de_la_web(tmp_path):
    import zipfile
    from tools.make_web_data import py_zip
    py_zip(str(tmp_path / "py.zip"))
    names = zipfile.ZipFile(tmp_path / "py.zip").namelist()
    assert "webgps.py" in names and "gps_fit.py" in names
