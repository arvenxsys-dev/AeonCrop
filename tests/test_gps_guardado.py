"""El ajuste con las marcas GPS se guarda en el ensayo: al volver a abrir la app queda como se marcó."""
import json
import os

import gps_fit as G
import trial_design as T
from ui import gps_fit_ui as F

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LAT, LON = -36.5, -72.1


def _d():
    d = T.normalize(json.load(open(os.path.join(ROOT, "assets", "disenos", "CANAS.json"))))
    d["geo"] = dict(T.default_geo(d, LAT, LON), bearing=0, side=T.default_side(d, 0))
    return d


def _marcar(d, k=1.03, dx=1.5):
    """Marca inicio y fin de las dos primeras hileras, con el ensayo real 3 % más largo y corrido al este."""
    real = dict(d["geo"], k=k)
    for t in G.targets(d):
        if t["row"] > 1:
            continue
        la, lo = T.to_latlon(real, t["u"], t["row"] * d["row_gap"] + 0.0)
        G.set_mark(d, t["key"], {"lat": la, "lon": lo + dx / (T.M_LAT * 0.8), "acc": 1.0, "n": 30})


def test_un_ensayo_con_marcas_sin_ajustar_se_ajusta_y_queda_guardado(tmp_path, monkeypatch):
    st = T.DesignStore(str(tmp_path))
    monkeypatch.setattr(F, "_store", lambda: st)
    monkeypatch.setattr(F, "predios", lambda: [])
    d = _d()
    antes = dict(d["geo"])
    _marcar(d)
    st.save(d)
    assert F.pending_fit(st.get(d["uid"]))
    assert F.autofit_all() == 1
    guardado = st.get(d["uid"])                       # como al volver a abrir la app
    assert guardado["gps"]["fit"] and guardado["geo"] != antes
    assert not F.pending_fit(guardado)
    assert F.autofit_all() == 0                       # una sola vez


def test_lo_que_la_persona_dejo_como_estaba_no_se_vuelve_a_ajustar(tmp_path, monkeypatch):
    st = T.DesignStore(str(tmp_path))
    monkeypatch.setattr(F, "_store", lambda: st)
    monkeypatch.setattr(F, "predios", lambda: [])
    d = _d()
    _marcar(d)
    d["gps"]["fit_off"] = True
    st.save(d)
    assert not F.pending_fit(d) and F.autofit_all() == 0
    assert "fit" not in st.get(d["uid"]).get("gps", {})


def test_sin_marcas_no_hay_nada_pendiente():
    assert not F.pending_fit(_d())
    assert not F.pending_fit({})


def test_el_ajuste_conserva_los_tramos_al_guardar_y_releer(tmp_path):
    st = T.DesignStore(str(tmp_path))
    d = _d()
    _marcar(d)
    r = F.compute_fit(d, G.current_ends(d), "rows")
    G.apply(d, r)
    st.save(d)
    relei = st.get(d["uid"])
    assert relei["geo"].get("adj") == d["geo"].get("adj") and relei["gps"]["fit"]


def test_hilera_1_al_este_no_se_guarda_sola(tmp_path, monkeypatch):
    """Si las marcas dejan la Hilera 1 al este, no se aplica sola (queda para revisarlo)."""
    st = T.DesignStore(str(tmp_path))
    monkeypatch.setattr(F, "_store", lambda: st)
    monkeypatch.setattr(F, "predios", lambda: [])
    d = _d()
    verdad = dict(d["geo"], side=-1)                                  # la realidad: la Hilera 1 queda al este
    for t in G.targets(d):
        if t["row"] in (0, 3):
            la, lo = T.to_latlon(verdad, t["u"], t["row"] * d["row_gap"])
            G.set_mark(d, t["key"], {"lat": la, "lon": lo, "acc": 1.0, "n": 20})
    st.save(d)
    r = F.compute_fit(d, G.current_ends(d), "rows")
    assert r and r.get("al_reves") is True
    assert F.autofit_all() == 0 and "fit" not in (st.get(d["uid"]).get("gps") or {})
