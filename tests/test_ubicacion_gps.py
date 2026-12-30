"""Cambiar la ubicación de un ensayo ajustado con GPS pregunta antes y deja cómo estaba (gps.before)."""
import copy
import json
import os

import pytest

pytest.importorskip("kivy")

import gps_fit as G                      # noqa: E402
import trial_design as T                 # noqa: E402
from ui import trial_map_ui as M         # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _ajustado():
    d = T.normalize(json.load(open(os.path.join(ROOT, "assets", "disenos", "CANAS.json"))))
    d["geo"] = dict(T.default_geo(d, -36.5, -72.1), bearing=0, side=T.default_side(d, 0))
    for t in G.targets(d)[:3]:
        la, lo = T.to_latlon(d["geo"], t["u"], t["row"] * d["row_gap"])
        G.set_mark(d, t["key"], {"lat": la, "lon": lo, "acc": 1.0, "n": 20})
    d["gps"]["fit"] = {"rms": 1.0, "solved": ["posición"], "t": "2026-01-01T00:00:00"}
    return d


def test_soltar_el_ajuste_guarda_como_estaba_y_deja_las_marcas():
    d = _ajustado()
    ubicacion = copy.deepcopy(d["geo"])
    marcas = copy.deepcopy(d["gps"]["marks"])
    assert M.is_fitted(d) and M.release_fit(d)
    assert d["gps"]["before"]["geo"] == ubicacion
    assert "fit" not in d["gps"] and d["gps"]["fit_off"] is True
    assert d["gps"]["marks"] == marcas
    assert not M.is_fitted(d)
    assert not M.release_fit(d)                          # ya no hay ajuste que soltar


def test_un_ensayo_sin_ajuste_no_cambia():
    d = T.normalize(json.load(open(os.path.join(ROOT, "assets", "disenos", "CANAS.json"))))
    antes = copy.deepcopy(d)
    assert not M.is_fitted(d) and not M.release_fit(d)
    assert d == antes


def test_el_ensayo_soltado_se_puede_volver_a_ajustar_a_sus_marcas():
    from ui import gps_fit_ui as F
    d = _ajustado()
    M.release_fit(d)
    assert not F.pending_fit(d)                          # no se reajusta solo a escondidas
    assert F.can_restore(dict(d, gps=dict(d["gps"], fit={"x": 1})))


def test_el_texto_dice_cuantas_marcas_y_que_no_se_borran():
    q = M.fit_question(_ajustado(), "Quitarlo del mapa")
    assert "3 marcas" in q and "Quitarlo del mapa" in q and "no se borran" in q and "Ajustar con GPS" in q


class _Pantalla:
    guard_fit = M.TrialMapScreen.guard_fit


def test_la_pregunta_se_hace_solo_si_esta_ajustado(tmp_path, monkeypatch):
    st = T.DesignStore(str(tmp_path))
    monkeypatch.setattr(M, "_store", lambda: st)
    preguntas = []
    import ui.common as C
    monkeypatch.setattr(C, "confirm", lambda titulo, texto, acciones: preguntas.append((titulo, texto, acciones)))
    sano = st.save(T.new_design("Sano"))
    hecho = []
    _Pantalla().guard_fit(sano, "Ajustarlo a mano", lambda: hecho.append(1))
    assert hecho == [1] and not preguntas                # sin ajuste: sigue directo
    fit = _ajustado()
    fit["uid"] = "ajustado"
    st.save(fit)
    hecho.clear()
    _Pantalla().guard_fit(fit, "Ajustarlo a mano", lambda: hecho.append(1))
    assert not hecho and len(preguntas) == 1             # con ajuste: pregunta y espera
    assert "Ajustarlo a mano" in preguntas[0][1]
    preguntas[0][2][0][1]()                              # la persona confirma
    assert hecho == [1]
    assert M.is_fitted(st.get("ajustado"))               # preguntar no cambia nada: soltar es al reemplazar


class _App:
    def toast(self, *_):
        pass


class _Mapa:
    chosen = "x"


class _Pant2:
    save_place = M.TrialMapScreen.save_place
    remove_from_map = M.TrialMapScreen.remove_from_map

    def __init__(self, placing=None):
        self.placing, self.map, self.vistos = placing, _Mapa(), []

    def load_trials(self):
        self.vistos.append("load")

    def on_pick(self, *a):
        self.vistos.append("pick")

    def show_all(self):
        self.vistos.append("all")


def _sin_red(monkeypatch, st):
    import ui.design_ui as D
    monkeypatch.setattr(M, "_store", lambda: st)
    monkeypatch.setattr(M, "app", lambda: _App())
    monkeypatch.setattr(D, "sync_now", lambda *a, **k: None)


def test_ajustar_a_mano_suelta_el_ajuste_y_guarda_como_estaba(tmp_path, monkeypatch):
    st = T.DesignStore(str(tmp_path))
    _sin_red(monkeypatch, st)
    d = _ajustado()
    anterior = copy.deepcopy(d["geo"])
    st.save(d)
    nueva = dict(d["geo"], lat=d["geo"]["lat"] + .001)
    _Pant2(placing={"d": d, "geo": nueva}).save_place()
    g = st.get(d["uid"])
    assert g["geo"]["lat"] == nueva["lat"] and "fit" not in g["gps"] and g["gps"]["fit_off"]
    assert g["gps"]["before"]["geo"]["lat"] == anterior["lat"] and g["gps"]["marks"]


def test_quitar_del_mapa_suelta_el_ajuste(tmp_path, monkeypatch):
    st = T.DesignStore(str(tmp_path))
    _sin_red(monkeypatch, st)
    import ui.common as C
    acciones = []
    monkeypatch.setattr(C, "confirm", lambda titulo, texto, a: acciones.append((texto, a)))
    d = _ajustado()
    st.save(d)
    _Pant2().remove_from_map(d)
    assert "ubicado con GPS" in acciones[0][0]
    acciones[0][1][0][1]()
    g = st.get(d["uid"])
    assert g["gps"]["before"]["geo"] and "fit" not in g["gps"] and g.get("map_off") and not g.get("geo")
