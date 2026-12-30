"""Con marcas GPS (guardadas por posición de hilera), mover, insertar, duplicar o eliminar hileras no se hace."""
import copy
import json
import os

import pytest

import gps_fit as G
import trial_design as T
from ui import gps_walk as W

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _d(marcas=True):
    d = T.normalize(json.load(open(os.path.join(ROOT, "assets", "disenos", "CANAS.json"))))
    d["geo"] = dict(T.default_geo(d, -36.5, -72.1), bearing=0, side=T.default_side(d, 0))
    if marcas:
        t = G.targets(d)[0]
        G.set_mark(d, t["key"], {"lat": -36.5, "lon": -72.1, "acc": 1.0, "n": 10})
    return d


def test_con_marcas_esta_bloqueado_y_sin_marcas_no():
    assert W.rows_locked(_d()) and not W.rows_locked(_d(False))


def test_el_texto_explica_y_ofrece_salidas():
    t = W.rows_locked_text(_d(), "Mover la hilera")
    assert "1 marca GPS" in t and "Mover la hilera" in t and "al final" in t and "Ajustar con GPS" in t


# ---- las acciones del editor (pantalla con Kivy)
pytest.importorskip("kivy")
from ui import design_ui as D           # noqa: E402


class _Editor:
    _locked = D.DesignEditor._locked
    move_row = D.DesignEditor.move_row
    move_row_to = D.DesignEditor.move_row_to
    dup_row = D.DesignEditor.dup_row
    del_row = D.DesignEditor.del_row

    def __init__(self, d, i=0):
        self.d, self.row_i, self.guardados = d, i, 0

    def save(self):
        self.guardados += 1


@pytest.fixture
def avisos(monkeypatch):
    out = []
    monkeypatch.setattr(D, "confirm", lambda titulo, texto, acciones: out.append((titulo, texto)))
    monkeypatch.setattr(D, "app", lambda: type("A", (), {"toast": lambda s, *a: None})())
    return out


def test_mover_una_hilera_con_marcas_avisa_y_no_cambia(avisos):
    d = _d()
    antes = [r["name"] for r in d["rows"]]
    e = _Editor(d, 0)
    e.move_row(1)
    assert [r["name"] for r in d["rows"]] == antes and e.guardados == 0 and len(avisos) == 1


def test_eliminar_con_marcas_avisa_y_no_cambia(avisos):
    d = _d()
    n = len(d["rows"])
    _Editor(d, 0).del_row()
    assert len(d["rows"]) == n and len(avisos) == 1


def test_duplicar_en_medio_no_pero_la_ultima_si(avisos):
    d = _d()
    n = len(d["rows"])
    _Editor(d, 0).dup_row()
    assert len(d["rows"]) == n and len(avisos) == 1                 # en medio: bloqueado
    e = _Editor(d, n - 1)
    e.dup_row()
    assert len(d["rows"]) == n + 1 and e.guardados == 1             # al final: sigue


def test_sin_marcas_todo_sigue_como_antes(avisos):
    d = _d(False)
    nombres = [r["name"] for r in d["rows"]]
    e = _Editor(d, 0)
    e.move_row(1)
    assert [r["name"] for r in d["rows"]][:2] == [nombres[1], nombres[0]] and e.guardados == 1
    assert not avisos


def test_las_marcas_se_conservan_y_gps_rows_tambien():
    d = _d()
    d["gps"]["rows"] = {"predio": "AM", "keys": ["a", "b"]}
    r = copy.deepcopy(T.normalize(d))
    assert r["gps"]["rows"] == {"predio": "AM", "keys": ["a", "b"]} and G.marks(r)
