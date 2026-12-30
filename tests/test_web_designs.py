"""Diseños en la web (web/designs.js): un guardado no pisa lo que el teléfono subió a Drive entretanto."""
import json
import os
import shutil
import subprocess

import pytest

NODE = shutil.which("node")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
pytestmark = pytest.mark.skipif(NODE is None, reason="sin Node.js")

BASE = {"uid": "abc", "name": "Ensayo", "place": "AM", "spacing": 0.35, "rows": [{"name": "Hilera 1", "items": []}],
        "updated": "2026-12-01T10:00:00.000"}
GPS = {"geo": {"lat": -39.8, "lon": -73.2, "bearing": 12.0, "side": 1, "pw": [[[0, 0, 0], [5, .2, .1], [9, 0, 0]]]},
       "gps": {"marks": [{"key": "0:head", "lat": -39.8, "lon": -73.2, "acc": .5, "n": 3}], "fit": {"rms": .3}},
       "field": None, "updated": "2026-12-30T09:00:00.000"}


def _run(tmp_path, cases):
    src, out = tmp_path / "in.json", tmp_path / "out.json"
    src.write_text(json.dumps({"cases": cases}), encoding="utf-8")
    subprocess.run([NODE, os.path.join(ROOT, "tests", "web_designs.mjs"), str(src), str(out)], check=True, cwd=ROOT)
    return json.loads(out.read_text(encoding="utf-8"))


def test_editar_otra_cosa_conserva_el_ajuste_gps_del_telefono(tmp_path):
    r, = _run(tmp_path, [{"base": BASE, "phone": GPS, "web": {"name": "Ensayo renombrado"}, "confirm": False}])
    assert r["drive"]["name"] == "Ensayo renombrado"                  # lo editado en la web sube…
    assert r["drive"]["geo"] == GPS["geo"] and r["drive"]["gps"] == GPS["gps"]     # …sin perder el ajuste
    assert r["local"]["geo"] == GPS["geo"] and r["drive"]["updated"] > GPS["updated"]


def test_sin_cambios_en_drive_se_guarda_como_siempre(tmp_path):
    r, = _run(tmp_path, [{"base": BASE, "phone": None, "web": {"name": "Otro", "geo": GPS["geo"]}, "confirm": False}])
    assert r["drive"]["name"] == "Otro" and r["drive"]["geo"] == GPS["geo"] and r["uploads"] == 1


@pytest.mark.parametrize("confirm", [False, True])
def test_si_los_dos_cambiaron_lo_mismo_se_avisa(tmp_path, confirm):
    """La web ubica a mano y el teléfono ajustó con GPS (o los dos cambiaron hileras): no se pisa."""
    web = {"geo": {"lat": -39.9, "lon": -73.3, "bearing": 200.0, "side": -1}}
    phone_rows = {"rows": [{"name": "Hilera 1", "items": [{"t": "plot", "code": "A", "holes": 10}]}], "updated": GPS["updated"]}
    for phone in (GPS, phone_rows):
        r, = _run(tmp_path, [{"base": BASE, "phone": phone, "web": web if phone is GPS else {"name": "X"}, "confirm": confirm}])
        assert r["uploads"] == 0 and r["drive"] == {**BASE, **phone}           # Drive queda como lo dejó el teléfono
        if confirm:                                                            # «cargar la versión nueva»
            assert r["result"] == "adopted" and all(r["local"].get(k) == v for k, v in phone.items())
        else:
            assert "cambió en otro equipo" in r["error"]


def test_guardado_automatico_no_pisa_ni_pregunta(tmp_path):
    """La ubicación automática por sector (trialmap) sobre datos viejos: queda la de Drive."""
    r, = _run(tmp_path, [{"base": BASE, "phone": GPS, "web": {"field": {"predio": "AM", "keys": ["1"], "auto": True}},
                          "confirm": True, "auto": True}])
    assert r["uploads"] == 0 and r["result"] == "adopted" and r["local"]["geo"] == GPS["geo"] and not r["local"].get("field")
