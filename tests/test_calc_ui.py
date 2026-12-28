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


def test_rows_show_what_was_saved(ui):
    import calculadora_db as D
    db = D.open_db()
    assert [e["nombre"] for e in ui.envases()] == [e["nombre"] for e in db.envases()]
    caja = db.agregar_envase("Caja [1]", "412,5")
    db.guardar({"nombre": "Hilera [5]", "modo": "planta", "bruto": "8.63", "unidad": "kg", "envase": caja, "plantas": "51"})
    db.cambiar_envase(caja["id"], "Caja [1]", 900)
    x = ui.historial()[0]
    f = ui.fila(x)
    assert "161,1 g/planta" in f["subtitle"] and D.fecha_texto(x["fecha"]) in f["subtitle"]
    assert f["value"] == "—" and "[" not in f["title"]          # sin plantas/ha; «[» no es formato


def test_calculator_survives_a_broken_database(ui, monkeypatch):
    import sqlite3

    import calculadora_db as D

    def falla(*_a):
        raise sqlite3.OperationalError("disk I/O error")
    monkeypatch.setattr(D, "open_db", falla)
    assert ui.envases() == [{"id": None, **D.SIN_ENVASE}] and ui.historial() == []


def test_loaded_only_when_opened():
    src = open(os.path.join(os.path.dirname(os.path.dirname(__file__)), "ui", "yield_ui.py"), encoding="utf-8").read()
    assert not [ln for ln in src.splitlines() if ln.startswith(("import ui.calc_ui", "from ui.calc_ui"))]
