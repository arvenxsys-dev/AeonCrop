"""Con el norte arriba, la Hilera 1 es la más al oeste y el número crece hacia el este (CLAUDE.md):
al ubicar un ensayo a mano, girarlo no puede dejar la Hilera 1 al este; «Hileras al otro lado» es
una excepción a mano que se conserva y se avisa."""
import json
import math
import os
from types import SimpleNamespace

import pytest

import trial_design as T

pytest.importorskip("kivymd")
if os.name == "posix" and not os.environ.get("DISPLAY"):
    pytest.skip("necesita una pantalla (xvfb-run)", allow_module_level=True)

from ui import trial_map_ui as M          # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LAT, LON = -36.5, -72.1
CASI_NORTE_SUR = (0, 15, 30, 330, 345, 150, 165, 180, 195, 210)      # las hileras corren casi de norte a sur


def _claro(bearing) -> bool:
    """Rumbo lejos de las diagonales (45°, 135°…), donde la regla no depende de cómo se decida un rumbo inclinado."""
    return min(abs((bearing - x + 180) % 360 - 180) for x in (0, 180)) <= 30


def _diseno():
    return T.normalize(json.load(open(os.path.join(ROOT, "assets", "disenos", "CANAS.json"))))


def _pantalla(monkeypatch, bearing=0, flip=False, side=None):
    d = _diseno()
    geo = T.default_geo(d, LAT, LON)
    geo["bearing"] = bearing
    geo["side"] = side if side is not None else M.side_for(d, bearing, flip)
    avisos = []
    monkeypatch.setattr(M, "app", lambda: SimpleNamespace(toast=avisos.append))
    s = SimpleNamespace(placing={"d": d, "geo": geo, "flip": flip}, load_trials=lambda: None, place_ui=lambda: None)
    for nombre in ("_center", "_recenter", "rotate", "flip_side", "_warn_row1", "bring_here"):
        setattr(s, nombre, getattr(M.TrialMapScreen, nombre).__get__(s))
    return s, avisos


def _centro(s):
    return T.to_latlon(s.placing["geo"], *[(a + b) / 2 for a, b in zip(T.extent(s.placing["d"])[:2], T.extent(s.placing["d"])[2:])])


def _metros(a, b):
    return math.hypot((a[0] - b[0]) * T.M_LAT, (a[1] - b[1]) * T.M_LAT * math.cos(math.radians(LAT)))


@pytest.mark.parametrize("bearing", CASI_NORTE_SUR)
def test_la_regla_vale_en_cada_rumbo(bearing):
    d = _diseno()
    geo = dict(T.default_geo(d, LAT, LON), bearing=bearing, side=M.side_for(d, bearing))
    assert not M.row1_east(d, geo)


def test_girar_180_no_deja_la_hilera_1_al_este(monkeypatch):
    s, avisos = _pantalla(monkeypatch, bearing=0)
    antes = _centro(s)
    for _ in range(12):                                   # 12 × 15° con los botones
        s.rotate(15)
        if _claro(s.placing["geo"]["bearing"]):
            assert not M.row1_east(s.placing["d"], s.placing["geo"]), s.placing["geo"]["bearing"]
    assert s.placing["geo"]["bearing"] == pytest.approx(180)
    assert not M.row1_east(s.placing["d"], s.placing["geo"])
    assert _metros(_centro(s), antes) < .01 and not avisos            # el ensayo giró sobre su centro


def test_girar_a_la_izquierda_tambien(monkeypatch):
    s, _ = _pantalla(monkeypatch, bearing=10)
    for _ in range(20):
        s.rotate(-15)
        b = s.placing["geo"]["bearing"]
        if _claro(b):
            assert not M.row1_east(s.placing["d"], s.placing["geo"]), b


def test_la_excepcion_a_mano_se_conserva_y_se_avisa(monkeypatch):
    s, avisos = _pantalla(monkeypatch, bearing=0)
    s.flip_side()                                          # «Hileras al otro lado»
    assert s.placing["flip"] and M.row1_east(s.placing["d"], s.placing["geo"])
    assert avisos[-1] == "La Hilera 1 queda al este"
    for _ in range(12):
        s.rotate(15)
        if _claro(s.placing["geo"]["bearing"]):
            assert M.row1_east(s.placing["d"], s.placing["geo"])      # sigue la excepción
    assert s.placing["geo"]["bearing"] == pytest.approx(180) and M.row1_east(s.placing["d"], s.placing["geo"])
    assert avisos[-1] == "La Hilera 1 queda al este"
    s.flip_side()                                          # volver a la regla
    assert not s.placing["flip"] and not M.row1_east(s.placing["d"], s.placing["geo"])
    n = len(avisos)
    s.rotate(15)
    assert len(avisos) == n


def test_dar_vuelta_y_traer_al_centro_no_saltan(monkeypatch):
    s, _ = _pantalla(monkeypatch, bearing=20)
    antes = _centro(s)
    s.flip_side()
    assert _metros(_centro(s), antes) < .01               # antes saltaba: se dio vuelta sobre la cabecera
    lado, rumbo = s.placing["geo"]["side"], s.placing["geo"]["bearing"]
    s._recenter(LAT + .001, LON)                          # «Traer al centro»: no cambia el lado ni el rumbo
    assert (s.placing["geo"]["side"], s.placing["geo"]["bearing"]) == (lado, rumbo)


def test_una_ubicacion_guardada_no_se_recalcula(monkeypatch):
    """Se abre tal cual estaba; si su lado era contrario a la regla queda como excepción (con aviso)."""
    d = _diseno()
    geo = dict(T.default_geo(d, LAT, LON), bearing=180, side=1)        # lo que dejaba el giro de antes
    assert M.row1_east(d, geo)
    s, _ = _pantalla(monkeypatch, bearing=180, side=1)
    s.placing["flip"] = int(geo["side"]) != T.default_side(d, geo["bearing"])
    assert s.placing["flip"] and s.placing["geo"]["side"] == 1
    s.flip_side()                                         # un toque la deja como manda la regla
    assert not M.row1_east(s.placing["d"], s.placing["geo"])


def test_un_ensayo_de_una_sola_hilera_no_avisa():
    d = _diseno()
    d["rows"] = d["rows"][:1]
    assert not M.row1_east(d, dict(T.default_geo(d, LAT, LON), side=-1))


def test_avisos_del_ajuste_por_gps():
    from ui import gps_track_ui as G
    assert G.fit_warnings({}) == []
    assert G.fit_warnings({"warn": "revise la hilera 3"}) == ["revise la hilera 3"]
    t = G.fit_warnings({"al_reves": True, "warn": "x"})
    assert t[0] == "x" and "Hilera 1 queda al este" in t[1] and "no se cambió nada" in t[1]
