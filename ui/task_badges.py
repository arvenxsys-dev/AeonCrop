"""
ui/task_badges.py
=================
Insignias flotantes de SINCRONIZAR y RESPALDO (Google Drive), encima de todo: así se puede
seguir trabajando mientras corren.

* Por defecto, una al lado de la otra en la franja del título, a la izquierda de los botones de
  arriba. En los inicios (sin esa franja), a la derecha y bajo los botones.
* Se pueden arrastrar con el dedo; cada una recuerda dónde se dejó (en el teléfono).

* Aparecen solo cuando el usuario pide sincronizar o respaldar (no en lo automático).
* Anillo con el avance y el porcentaje: rojo → amarillo → verde.
* Al tocarla mientras corre: el porcentaje, en qué va y el tiempo estimado que falta.
* Al terminar quedan en «Listo» (verde) o «Nada» (azul: no había nada que sincronizar o
  respaldar) unos segundos y se desvanecen solas; tocarlas antes muestra el detalle.
* «Error» (rojo) NO desaparece hasta que se toca.

Se pueden llamar desde cualquier hilo: `start`, `update` y `finish` pasan al hilo de Kivy.
"""
from __future__ import annotations

import time

from kivy.clock import Clock, mainthread
from kivy.core.window import Window
from kivy.lang import Builder
from kivy.metrics import dp
from kivy.properties import NumericProperty, StringProperty
from kivy.uix.behaviors import ButtonBehavior
from kivy.uix.floatlayout import FloatLayout
from kivymd.app import MDApp

from platform_utils import global_get, global_set

RED, YELLOW, GREEN, BLUE = "#D64545", "#E3A919", "#2E9E50", "#2F7FD6"
KINDS = {   # tipo -> (ícono, nombre, columna por defecto: 0 = la de la derecha)
    "sync": ("sync", "Sincronización", 0),
    "backup": ("cloud-upload-outline", "Respaldo", 1),
}
POS_KEY = "task_badges_pos"     # {tipo: [x, y]} como fracción del ancho y alto de la pantalla
BAR_TOP_DP, BAR_RIGHT_DP = 5, 94    # en la franja del título, dejando libres dos botones
HOME_TOP_DP, HOME_RIGHT_DP = 64, 12  # en los inicios: bajo la fila de botones (campana)
HOMES = ("crops", "launch")   # pantallas sin franja de título
SHOW_S, FADE_S = 4, .5          # «Listo» y «Nada»: cuánto se ven y cuánto tardan en desvanecerse
DRAG_DP = 10                    # moverse más que esto ya es arrastrar, no tocar

KV = """
#:import c ui.theme.c
<TaskBadge>:
    size_hint: None, None
    size: dp(48), dp(48)
    canvas.before:
        Color:
            rgba: 0, 0, 0, .18
        Ellipse:
            pos: self.x + dp(2), self.y - dp(3)
            size: self.size
        Color:
            rgba: 1, 1, 1, .97
        Ellipse:
            pos: self.pos
            size: self.size
        Color:
            rgba: c(root.ring, .18)
        Line:
            circle: self.center_x, self.center_y, self.width / 2 - dp(3)
            width: dp(2.4)
        Color:
            rgba: c(root.ring)
        Line:
            circle: self.center_x, self.center_y, self.width / 2 - dp(3), 0, 360 * max(.01, root.frac)
            width: dp(2.4)
            cap: "round"
    MDIcon:
        icon: root.icon
        theme_text_color: "Custom"
        text_color: c(root.ring)
        font_size: dp(16)
        halign: "center"
        size_hint: None, None
        size: dp(18), dp(18)
        pos: root.center_x - dp(9), root.center_y - dp(1)
        canvas.before:
            PushMatrix
            Rotate:
                angle: root.angle
                origin: self.center
        canvas.after:
            PopMatrix
    Label:
        text: root.label
        bold: True
        font_size: dp(10.5)
        color: c("#22261C")
        size_hint: None, None
        size: root.width, dp(12)
        pos: root.x, root.center_y - dp(13)
"""


def remaining(started: float, frac: float, now: float | None = None, samples: list | None = None) -> str:
    """«quedan ~3 min»: lo que falta al ritmo RECIENTE (vacío al principio, cuando aún no se sabe).

    samples: [(hora, fracción)] de los últimos avances. Con ellos se mide el ritmo de los
    últimos minutos; así una pausa larga (teléfono dormido, sin señal un rato) no infla el
    cálculo, como pasaba al dividir por todo el tiempo desde que se empezó."""
    now = time.time() if now is None else now
    spent = now - started
    if not started or frac < .05 or spent < 3:
        return "calculando el tiempo restante…"
    left = spent * (1 - frac) / frac
    if samples and now - samples[-1][0] > STALL_S:
        return "sin avance hace un rato (¿sin señal?)"
    if samples and len(samples) >= 2:
        t0, f0 = samples[0]
        t1, f1 = samples[-1]
        if f1 - f0 > .004 and t1 - t0 >= 3:
            left = (t1 - t0) * (1 - f1) / (f1 - f0)
        elif len(samples) < 3:
            return "calculando el tiempo restante…"
    if left < 45:
        return "queda menos de 1 min"
    mins = round(left / 60)
    return f"quedan ~{mins} min" if mins < 60 else f"quedan ~{mins // 60} h {mins % 60:02d} min"


WINDOW_S = 180        # el ritmo se mide con los avances de los últimos 3 min
STALL_S = 150         # sin avances en este tiempo: se avisa en vez de inventar una hora


def _color(frac: float) -> str:
    return RED if frac < 1 / 3 else YELLOW if frac < 2 / 3 else GREEN


class TaskBadge(ButtonBehavior, FloatLayout):
    icon = StringProperty("sync")
    label = StringProperty("0%")
    ring = StringProperty(RED)
    frac = NumericProperty(0)
    angle = NumericProperty(0)
    state_ = StringProperty("run")      # run | done | empty | error
    text = StringProperty("")
    started = NumericProperty(0)        # time.time() al empezar (para el tiempo restante)

    def __init__(self, kind: str, **kw):
        super().__init__(**kw)
        self.kind = kind
        self.icon = KINDS[kind][0]
        self._spin = Clock.schedule_interval(self._turn, 1 / 30)
        self._t0 = None
        self.dragging = False
        self.shown = 0.0                # segundos a la vista desde que terminó
        self._screen = _screen()

    # ------------------------------------------------------------ arrastrar
    def on_touch_down(self, touch):
        if self.collide_point(*touch.pos):
            self._t0 = (touch.x, touch.y, self.x, self.y)
            self.dragging = False
        return super().on_touch_down(touch)

    def on_touch_move(self, touch):
        if touch.grab_current is self and self._t0:
            x0, y0, bx, by = self._t0
            if not self.dragging and abs(touch.x - x0) + abs(touch.y - y0) > dp(DRAG_DP):
                self.dragging = True
            if self.dragging:
                self.pos = clamp(bx + touch.x - x0, by + touch.y - y0, self.width)
                return True
        return super().on_touch_move(touch)

    def on_touch_up(self, touch):
        if touch.grab_current is self and self.dragging:
            touch.ungrab(self)
            self.dragging, self._t0, self.state = False, None, "normal"
            saved = _saved()
            saved[self.kind] = [self.x / max(1, Window.width), self.y / max(1, Window.height)]
            global_set(POS_KEY, saved)
            return True                      # moverla no la cierra
        return super().on_touch_up(touch)

    def _turn(self, dt):
        if self._screen != _screen():        # cambió de pantalla: con o sin franja de título
            self._screen = _screen()
            _place()
        if self.state_ in ("done", "empty"):
            self._fade(dt)
        elif self.state_ == "run" and self.kind == "sync":
            self.angle = (self.angle - 8) % 360

    def _fade(self, dt):
        """«Listo» y «Nada» se van solas. Con el dedo encima, la cuenta vuelve a empezar; el
        tiempo con la app en segundo plano no cuenta (llega como un solo paso largo)."""
        self.shown = 0.0 if self.state == "down" or self.dragging else self.shown + min(dt, .1)
        self.opacity = max(0.0, min(1.0, 1 - (self.shown - SHOW_S) / FADE_S))
        if self.opacity <= 0:
            _remove(self.kind)

    def on_release(self):
        app = MDApp.get_running_app()
        name = KINDS[self.kind][1]
        if self.state_ == "run":
            eta = remaining(self.started, self.frac, samples=getattr(self, "samples", None))
            app.toast(f"{name}: {int(self.frac * 100)} %" + (f" · {self.text}" if self.text else "")
                      + (f" · {eta}" if eta else ""))
            return
        if self.text:
            app.toast(f"{name}: {self.text}")
        _remove(self.kind)


_badges: dict[str, TaskBadge] = {}
_loaded = False


def clamp(x: float, y: float, size: float) -> tuple[float, float]:
    m = dp(6)
    return (min(max(x, m), max(m, Window.width - size - m)),
            min(max(y, m), max(m, Window.height - size - m)))


def _saved() -> dict:
    v = global_get(POS_KEY, None)
    return dict(v) if isinstance(v, dict) else {}


def _screen() -> str:
    return getattr(getattr(MDApp.get_running_app(), "sm", None), "current", "") or ""


def default_pos(kind: str, size: float) -> tuple[float, float]:
    """Una al lado de la otra: en la franja del título o, en los inicios, bajo los botones."""
    top, right = (HOME_TOP_DP, HOME_RIGHT_DP) if _screen() in HOMES else (BAR_TOP_DP, BAR_RIGHT_DP)
    return (Window.width - dp(right) - size - KINDS[kind][2] * (size + dp(6)),
            Window.height - dp(top) - size)


def _place(*_):
    saved = _saved()
    for kind, b in _badges.items():
        if b.dragging:
            continue
        if kind in saved:
            fx, fy = saved[kind]
            b.pos = clamp(fx * Window.width, fy * Window.height, b.width)
        else:
            b.pos = clamp(*default_pos(kind, b.width), b.width)


def _remove(kind: str):
    b = _badges.pop(kind, None)
    if b is not None:
        b._spin.cancel()
        if b.parent is not None:
            b.parent.remove_widget(b)


@mainthread
def start(kind: str, text: str = "") -> None:
    """Muestra (o reinicia) la insignia: el usuario pidió sincronizar o respaldar."""
    global _loaded
    if not _loaded:
        Builder.load_string(KV)
        Window.bind(size=_place)
        _loaded = True
    b = _badges.get(kind)
    if b is None:
        b = _badges[kind] = TaskBadge(kind)
        Window.add_widget(b)
    b.state_, b.frac, b.label, b.ring, b.text, b.angle = "run", 0, "0%", RED, text, 0
    b.shown, b.opacity = 0.0, 1
    b.started = time.time()
    b.samples = [(b.started, 0.0)]
    b.icon = KINDS[kind][0]
    _place()


def active(kind: str) -> bool:
    b = _badges.get(kind)
    return b is not None and b.state_ == "run"


@mainthread
def update(kind: str, frac: float, text: str = "") -> None:
    b = _badges.get(kind)
    if b is None or b.state_ != "run":
        return
    frac = max(b.frac, min(.99, float(frac)))      # no retrocede; 100 % solo al terminar
    now = time.time()
    sm = getattr(b, "samples", None) or []
    if sm and now - sm[-1][0] > STALL_S:           # hubo una pausa: el ritmo se mide desde ahora
        sm = []
    if not sm or frac > sm[-1][1]:
        sm.append((now, frac))
    b.samples = [x for x in sm if now - x[0] <= WINDOW_S][-40:] or sm[-1:]
    b.frac, b.label, b.ring = frac, f"{int(frac * 100)}%", _color(frac)
    if text:
        b.text = text


@mainthread
def finish(kind: str, state: str = "done", text: str = "") -> None:
    """state: done (Listo, verde) | empty (no había nada: azul) | error (rojo)."""
    b = _badges.get(kind)
    if b is None:
        return
    took = time.time() - b.started if b.started else 0
    if took >= 60 and state != "error":
        text = (text + " · " if text else "") + f"demoró {round(took / 60)} min"
    b.state_, b.frac, b.angle, b.text = state, 1, 0, text
    b.label, b.ring = {"done": ("Listo", GREEN), "empty": ("Nada", BLUE),
                       "error": ("Error", RED)}.get(state, ("Listo", GREEN))
    b.icon = {"done": "check-bold", "empty": "check", "error": "alert-circle-outline"}.get(state, "check")
