"""Mover, agregar, duplicar o eliminar hileras: las marcas GPS y los ajustes las siguen (gps_fit.remap_rows)."""
import copy
import json
import os

import pytest

pytest.importorskip("kivy")

import gps_fit as G                      # noqa: E402
import trial_design as T                 # noqa: E402
from ui import design_ui as D            # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _d():
    d = T.normalize(json.load(open(os.path.join(ROOT, "assets", "disenos", "CANAS.json"))))
    d["geo"] = dict(T.default_geo(d, -36.5, -72.1), bearing=0, side=T.default_side(d, 0))
    for t in G.targets(d):
        la, lo = T.to_latlon(d["geo"], t["u"], t["row"] * d["row_gap"])
        G.set_mark(d, t["key"], {"lat": la, "lon": lo, "acc": 1.0, "n": 20})
    return d


class _Editor:
    _rows_changed = D.DesignEditor._rows_changed
    move_row = D.DesignEditor.move_row
    move_row_to = D.DesignEditor.move_row_to
    add_row = D.DesignEditor.add_row
    dup_row = D.DesignEditor.dup_row
    del_row = D.DesignEditor.del_row

    def __init__(self, d, i=0):
        self.d, self.row_i, self.sel, self.guardados = d, i, -1, 0

    def save(self):
        self.guardados += 1


@pytest.fixture
def avisos(monkeypatch):
    out = []

    def conf(titulo, texto, acciones):
        out.append((titulo, texto))
        if titulo == "Eliminar hilera" and acciones:
            acciones[0][1]()
    monkeypatch.setattr(D, "confirm", conf)
    monkeypatch.setattr(D, "app", lambda: type("A", (), {"toast": lambda s, *a: None})())
    return out


def _ult(d, i, e="head"):
    return G.marks(d)[f"{i}:{e}"]


def test_mover_una_hilera_lleva_sus_marcas(avisos):
    d = _d()
    nombres = [r["name"] for r in d["rows"]]
    m0, m1 = copy.deepcopy(_ult(d, 0)), copy.deepcopy(_ult(d, 1))
    e = _Editor(d, 0)
    e.move_row(1)
    assert [r["name"] for r in d["rows"]][:2] == [nombres[1], nombres[0]] and e.guardados == 1
    assert (_ult(d, 1)["lat"], _ult(d, 1)["lon"]) == (m0["lat"], m0["lon"])      # la marca de la Hilera 1 sigue a su hilera
    assert (_ult(d, 0)["lat"], _ult(d, 0)["lon"]) == (m1["lat"], m1["lon"])


def test_mover_a_otro_lugar_y_agregar_al_final(avisos):
    d = _d()
    n = len(d["rows"])
    m0 = copy.deepcopy(_ult(d, 0))
    e = _Editor(d, 0)
    e.row_i = 0
    # mover la primera al último lugar
    orden = list(range(n))
    orden.append(orden.pop(0))
    rows = d["rows"]
    old = list(rows)
    rows.append(rows.pop(0))
    e._rows_changed(orden, old)
    assert (_ult(d, n - 1)["lat"], _ult(d, n - 1)["lon"]) == (m0["lat"], m0["lon"])
    e.add_row()
    assert len(d["rows"]) == n + 1 and f"{n}:head" not in G.marks(d)             # la nueva no tiene marcas
    assert (_ult(d, n - 1)["lat"], _ult(d, n - 1)["lon"]) == (m0["lat"], m0["lon"])


def test_duplicar_no_copia_las_marcas(avisos):
    d = _d()
    n = len(d["rows"])
    m1 = copy.deepcopy(_ult(d, 1))
    e = _Editor(d, 0)
    e.dup_row()
    assert len(d["rows"]) == n + 1
    assert f"1:head" not in G.marks(d)                                           # la copia (hilera 2) no trae marcas
    assert (_ult(d, 2)["lat"], _ult(d, 2)["lon"]) == (m1["lat"], m1["lon"])      # la que era 2 ahora es 3
    assert (_ult(d, 0)["lat"], _ult(d, 0)["lon"]) == (G.marks(d)["0:head"]["lat"], G.marks(d)["0:head"]["lon"])


def test_eliminar_avisa_cuantas_marcas_se_borran(avisos):
    d = _d()
    n = len(d["rows"])
    m1 = copy.deepcopy(_ult(d, 1))
    e = _Editor(d, 0)
    e.del_row()
    assert "2 marcas GPS" in avisos[0][1] and len(d["rows"]) == n - 1
    assert (_ult(d, 0)["lat"], _ult(d, 0)["lon"]) == (m1["lat"], m1["lon"])      # la que era 2 pasa a 1
    assert f"{n - 1}:head" not in G.marks(d)


def test_ensayo_ligado_a_hileras_del_plano_avisa_de_la_nueva(avisos):
    d = _d()
    d["field"] = {"predio": "AM", "keys": ["a", "b", "c", "d"][:len(d["rows"])], "head": "N", "shift": 0, "shifts": {}}
    e = _Editor(d, 0)
    e.add_row()
    textos = " ".join(t for _t, t in avisos)
    assert "hileras reales del plano" in textos and "Elegir sus hileras reales" in textos


def test_guardar_reabrir_y_volver_a_como_estaba_despues_de_reordenar(tmp_path, avisos):
    st = T.DesignStore(str(tmp_path))
    d = _d()
    r = G.compute_fit(d, G.current_ends(d), "rows")
    G.remember(d)
    G.apply(d, r)
    antes = copy.deepcopy(d["gps"]["before"]["geo"])
    e = _Editor(d, 0)
    e.move_row(1)
    st.save(d)
    g = st.get(d["uid"])                                  # «volver a abrir»
    assert g["gps"]["marks"] and (g["gps"].get("fit") or g["gps"].get("fit_off"))
    marcas_ok = {m["key"] for m in g["gps"]["marks"]} == {m["key"] for m in G.marks(d).values()}
    assert marcas_ok
    if G.can_restore(g):
        assert G.restore(g) and g["geo"]["lat"] == antes["lat"]                   # vuelve a como estaba
        assert "fit" not in g["gps"] and g["gps"]["fit_off"]
