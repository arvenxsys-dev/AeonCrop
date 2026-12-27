"""Personajes e íconos «vivos»: están todos los dibujos y abrir un ícono entra una sola vez."""
import os

import pytest

pytest.importorskip("kivy")
if os.name == "posix" and not os.environ.get("DISPLAY"):
    pytest.skip("necesita una pantalla (xvfb-run)", allow_module_level=True)


def _exists(p):
    return os.path.isfile(p) and os.path.getsize(p) > 500


def test_all_drawings_exist():
    import crops
    from ui import assistant, theme
    keep = theme.crop_id
    try:
        for cid in crops.MASCOTS:
            theme.crop_id = cid
            assert all(_exists(assistant.image_for("cultivo", p)) for p in assistant.POSES), cid
            for n in ("fenologia", "cosecha", "rendimiento", "plantas", "tiempo", "variedades"):
                assert theme.vivo(n, 2).endswith(os.path.join(cid, f"i_{n}.png")), (cid, n)
    finally:
        theme.crop_id = keep
    for who in assistant.NAMES:
        assert all(_exists(assistant.image_for(who, p)) for p in assistant.POSES)
    for name, _f in theme.VIVOS.values():
        assert all(_exists(theme.vivo(name, k)) for k in range(3)), name


def test_vivos_icons_and_classic():
    from ui import theme
    base = theme.START_NOTEBOOK
    theme.configure("frambuesa", "pastel", None, "vivos")
    try:
        assert theme.START_NOTEBOOK.endswith("cuaderno_2.png")
        assert theme.nav_icon("preview", True) != theme.nav_icon("preview", False)
    finally:
        theme.configure(None, None, None, "ninguno")
    assert theme.START_NOTEBOOK == base


def _layer(monkeypatch, mode="siempre"):
    from ui import assistant

    class Icon:
        x = y = 100
        width = height = 60

        def to_window(self, x, y):
            return x, y

    class Tile:
        icon = Icon()
        shown = 0

        def frame(self, k):
            self.shown = k

    class SM:
        current = "crops"
        current_screen = None
    monkeypatch.setattr(assistant, "mode", lambda: mode)
    lay = assistant.AssistantLayer.__new__(assistant.AssistantLayer)
    monkeypatch.setattr(assistant.Mascot, "preload", lambda self, *a: None)
    monkeypatch.setattr(assistant.Mascot, "set", lambda self, pose: setattr(self, "pose", pose))
    lay.__init__(SM())
    return lay, Tile()


def _run(seconds):
    import time
    from kivy.clock import Clock
    end = time.monotonic() + seconds
    while time.monotonic() < end:
        Clock.tick()


def test_open_runs_action_once(monkeypatch):
    lay, tile = _layer(monkeypatch)
    calls = []
    assert lay.open_with(tile, "nb", lambda: calls.append(1))
    assert not calls
    _run(1.4)
    assert calls == [1] and tile.shown == 2


def test_second_tap_enters_now_and_other_tile_cancels(monkeypatch):
    lay, tile = _layer(monkeypatch)
    calls = []
    lay.open_with(tile, "nb", lambda: calls.append("nb"))
    assert lay.open_with(tile, "nb", lambda: calls.append("nb")) and calls == ["nb"]
    _, other = _layer(monkeypatch)
    lay.open_with(tile, "nb", lambda: calls.append("viejo"))
    assert lay.open_with(other, "diseno", lambda: calls.append("diseno"))
    _run(1.4)
    assert calls == ["nb", "diseno"] and tile.shown == 0


def test_never_mode_opens_at_once(monkeypatch):
    lay, tile = _layer(monkeypatch, "nunca")
    assert not lay.open_with(tile, "nb", lambda: None)      # la tarjeta entra sola, sin esperar


def test_free_lanes_never_touch_content():
    from ui.assistant import free_lanes
    boxes = [(0, 0, 400, 300), (0, 380, 180, 420), (0, 520, 400, 800)]
    lanes = free_lanes(boxes, 400, 800, 72, 6, 80)
    assert lanes
    for x0, x1, y in lanes:
        assert x1 - x0 >= 80
        assert not any(b[0] < x1 and b[2] > x0 and b[1] < y + 72 and b[3] > y for b in boxes)
    assert not free_lanes([(0, 0, 400, 800)], 400, 800, 50, 6, 60)      # pantalla llena: no aparece


def test_no_speech_left():
    from ui import assistant
    assert not hasattr(assistant, "TIPS") and not hasattr(assistant, "Bubble")
