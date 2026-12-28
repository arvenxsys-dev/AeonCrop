"""Pantalla de la calculadora: lo que guarda en el equipo y los números que se leen de dos formas."""
import os

import pytest

pytest.importorskip("kivymd")
if os.name == "posix" and not os.environ.get("DISPLAY"):
    pytest.skip("necesita una pantalla (xvfb-run)", allow_module_level=True)


@pytest.fixture
def ui(monkeypatch):
    from kivy.factory import Factory
    from kivymd.uix.textfield import MDTextField
    if "Field" not in Factory.classes:                 # en la app viene de ui/kv/base.kv
        Factory.register("Field", cls=type("Field", (MDTextField,), {}))
    import platform_utils
    platform_utils.reset_global_cache()
    from ui import calc_ui
    yield calc_ui
    platform_utils.reset_global_cache()


def test_two_readings_only_when_ambiguous(ui):
    assert ui.lecturas("1.845") == ("1845", "1,845")
    for claro in ("", "8.63", "8,63", "1845", "1,845", "0.700", "1.845,5", "abc"):
        assert ui.lecturas(claro) is None, claro


def test_saved_only_on_this_device_and_survives_reopen(ui):
    import calculadora as C
    import platform_utils
    assert ui.envases() == C.ENVASES and ui.calculos() == []
    ui.guardar_envases(ui.envases()[:2] + [{"nombre": " Caja ", "tara": "412,5"}])
    with pytest.raises(C.DatoInvalido):
        ui.guardar_envases(ui.envases() + [{"nombre": "caja", "tara": 1}])
    ui.guardar_calculos([{"nombre": "A", "modo": "planta", "bruto": "8.63", "unidad": "kg",
                          "envase": {"nombre": "Caja", "tara": 412.5}, "plantas": "51"}])
    platform_utils.reset_global_cache()                 # como al cerrar y abrir la app
    assert ui.envases()[-1] == {"nombre": "Caja", "tara": 412.5}
    ui.guardar_envases([])                              # quitar todos no trae de vuelta los iniciales
    assert ui.envases() == []
    assert ui.calculos()[0]["envase"]["tara"] == 412.5  # el cálculo guarda su propia copia
    path = os.path.join(platform_utils.get_base_dir(), platform_utils.GLOBAL_FILE)
    assert "calc_lista" in open(path, encoding="utf-8").read()
    assert not any(k.startswith("calc_") for k in platform_utils.GLOBAL_KEYS)


def test_loaded_only_when_opened():
    src = open(os.path.join(os.path.dirname(os.path.dirname(__file__)), "ui", "yield_ui.py"), encoding="utf-8").read()
    assert not [ln for ln in src.splitlines() if ln.startswith(("import ui.calc_ui", "from ui.calc_ui"))]
