"""
Personajes de AeonCrop: la mascota del cultivo (Rubi, Fragi, Blu…), Crono y Kairo.

* La mascota del cultivo anda libre, pero solo por los espacios vacíos de cada pantalla: nunca
  se para sobre un texto, un botón ni una foto. Si no cabe en ninguna parte, no aparece; si al
  deslizar algo queda debajo, se cambia de lugar. Tras un rato sin toques se duerme.
* Al tocar un ícono «vivo» del inicio, el que corresponde corre hasta él, lo agarra y lo
  abre; recién entonces entra al módulo (un tercio de segundo; otro toque entra de inmediato).
* No hablan: solo reaccionan (saludan, celebran al guardar, piensan si algo falla).

Nunca atrapa un toque: lo que está debajo siempre se puede usar.
Modo (Ajustes): «siempre» (por defecto), «tocar» (solo al tocar) o «nunca».
Dibujos: assets/mascotas/<quien>/<pose>.png (tools/make_mascotas.py).
"""
from __future__ import annotations

import os
import random
import time

from kivy.animation import Animation
from kivy.clock import Clock
from kivy.core.image import Image as CoreImage
from kivy.core.window import Window
from kivy.graphics import Color, PopMatrix, PushMatrix, Rectangle, Scale
from kivy.metrics import dp
from kivy.properties import NumericProperty
from kivy.uix.behaviors import ButtonBehavior
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.image import Image
from kivy.uix.label import Label
from kivy.uix.layout import Layout
from kivy.uix.modalview import ModalView
from kivy.uix.textinput import TextInput
from kivy.uix.widget import Widget

from platform_utils import global_get, global_set, resource_path
from ui import theme

MODES = {"siempre": ("Libres por la pantalla", "Pasean por los espacios vacíos y abren los íconos que tocas"),
         "tocar": ("Solo al tocar", "Vienen a abrir el ícono y se van"),
         "nunca": ("Nunca", "Sin personajes: los íconos abren al instante")}
NAMES = ("crono", "kairo")
POSES = ("quieta", "paso1", "paso2", "salta", "agarra", "tira", "apunta", "levanta",
         "saluda", "celebra", "piensa", "duerme")
W = 300 / 275                         # proporción de los dibujos
SIZES = (72, 60, 50)                  # alto (dp): el mayor que quepa en el espacio vacío
SLEEP_S = 40                          # sin toques por este rato: se duerme
# tarjeta del inicio -> (quién la abre, con qué gesto)
OPENERS = {"feno": ("cultivo", "levanta"), "nb": ("cultivo", "tira"), "yield": ("cultivo", "levanta"),
           "plantas": ("cultivo", "tira"), "cosecha": ("cultivo", "tira"), "quick": ("cultivo", "apunta"),
           "timeline": ("crono", "tira"), "diseno": ("kairo", "tira"), "mapa": ("kairo", "tira"),
           "gps": ("kairo", "apunta"), "scout": ("kairo", "tira"), "ia": ("kairo", "apunta"),
           "iaplus": ("kairo", "apunta")}
# Pantallas donde se trabaja con precisión: ahí no pasea (solo viene a abrir íconos).
BUSY = {"launch", "onboarding", "measure", "observation", "rapidos_ensayo", "diseno", "mapa_ensayos",
        "gps_ensayos", "gps_ajuste", "ailab", "camera", "aeonlab"}

def mode() -> str:
    m = global_get("personajes_modo", "nunca" if global_get("assistant_mode") == "nunca" else "siempre")
    return m if m in MODES else "siempre"


def set_mode(m: str) -> None:
    global_set("personajes_modo", m)
    if _layer is not None:
        _layer.apply_mode()


def folder(who: str) -> str:
    crop = who if who in NAMES else theme.crop_id
    if not os.path.isdir(resource_path("assets", "mascotas", crop)):
        crop = "frambuesa"
    return crop


def image_for(who: str, pose: str = "saluda") -> str:
    """Dibujo de un personaje: Crono, Kairo o la mascota del cultivo elegido."""
    return resource_path("assets", "mascotas", folder(who), f"{pose}.png")


class Mascot(Widget):
    """Un personaje: cambia de pose y mira a la derecha (1) o a la izquierda (-1)."""
    sx = NumericProperty(1)
    sy = NumericProperty(1)
    face = NumericProperty(1)
    lift = NumericProperty(0)

    def __init__(self, who="cultivo", h=dp(72), **kw):
        super().__init__(size_hint=(None, None), size=(h * W, h), opacity=0, **kw)
        self.who, self.pose, self._tex, self._dir = who, "", {}, ""
        with self.canvas:
            PushMatrix()
            self._sc = Scale(origin=self.center)
            Color(1, 1, 1, 1)
            self._r = Rectangle()
            PopMatrix()
        self.bind(sx=self._upd, sy=self._upd, face=self._upd, lift=self._upd, pos=self._upd, size=self._upd)

    def _upd(self, *_):
        self._sc.x, self._sc.y = self.sx * self.face, self.sy
        self._sc.origin = (self.center_x, self.y)
        self._r.pos, self._r.size = (self.x, self.y + self.lift), self.size

    def _load(self, pose):
        if pose not in self._tex:
            self._tex[pose] = CoreImage(image_for(self.who, pose), mipmap=True).texture
        return self._tex[pose]

    def set(self, pose):
        d = folder(self.who)
        if d != self._dir:                     # cambió el cultivo: otros dibujos
            self._dir, self._tex, self.pose = d, {}, ""
        if pose != self.pose:
            self.pose = pose
            self._r.texture = self._load(pose)
            self._upd()

    def preload(self, poses=POSES):
        """Lee los dibujos de a uno por cuadro, para que ninguno trabe la animación."""
        self.set(self.pose or "quieta")
        todo, d = [p for p in poses if p not in self._tex], self._dir

        def step(*_):
            if todo and d == self._dir:
                self._load(todo.pop(0))
                Clock.schedule_once(step, .06)
        Clock.schedule_once(step, 0)


def _content(w, area: float):
    """(caja de lo que se ve o se toca en w, ¿seguir con sus hijos?). Los fondos no cuentan."""
    if w.opacity < .05 or w.width < 2 or w.height < 2:
        return None, False
    big = w.width * w.height > area * .5
    box = (0, 0, w.width, w.height)
    if isinstance(w, (ButtonBehavior, TextInput)) and not big:
        return box, False
    if isinstance(w, Label):
        if not (w.text or "").strip():
            return None, True
        tw, th = min(w.texture_size[0], w.width), min(w.texture_size[1], w.height)
        x = {"center": (w.width - tw) / 2, "right": w.width - tw}.get(w.halign, 0)
        y = {"top": w.height - th, "bottom": 0}.get(w.valign, (w.height - th) / 2)
        return (x, y, x + tw, y + th), True
    if isinstance(w, Image):
        return (box if w.texture and not big else None), True
    if not w.children and not isinstance(w, Layout) and len(w.canvas.children) and not big:
        return box, False                      # algo dibujado a mano (un gráfico, un mapa chico…)
    return None, True


def occupied(root, area: float) -> list:
    """Cajas (x0, y0, x1, y1), en la ventana, de todo lo que no se debe tapar."""
    out, todo = [], [root]
    while todo:
        w = todo.pop()
        box, deeper = _content(w, area)
        if box:
            x0, y0 = w.to_window(w.x + box[0], w.y + box[1])
            out.append((x0, y0, x0 + box[2] - box[0], y0 + box[3] - box[1]))
        if deeper:
            todo.extend(w.children)
    return out


def free_lanes(boxes: list, width: float, height: float, h: float, step: float, need: float) -> list:
    """Franjas vacías (x0, x1, y) de alto h donde cabe algo de ancho «need»."""
    lanes, y = [], step
    while y + h <= height - step:
        x = step
        for a, b in sorted((b[0], b[2]) for b in boxes if b[1] < y + h and b[3] > y):
            if a - x >= need:
                lanes.append((x, a, y))
            x = max(x, b)
        if width - step - x >= need:
            lanes.append((x, width - step, y))
        y += step
    return lanes


class AssistantLayer(FloatLayout):
    """Capa transparente sobre toda la app, con la mascota libre y la que viene a ayudar."""

    def __init__(self, sm=None, **kw):
        super().__init__(size=Window.size, **kw)
        Window.bind(size=lambda w, s: setattr(self, "size", s))
        self.sm = sm
        self.free = Mascot("cultivo")
        self.guest = Mascot("kairo", h=dp(80))
        for w in (self.free, self.guest):
            self.add_widget(w)
        self._life_ev = None
        self._lane = None                      # la franja vacía por donde anda: (x0, x1, y)
        self._turns = 0
        self._job = None                       # apertura en curso: [tarjeta, acción, eventos]
        self._last = time.monotonic()
        self._down = (0, 0)
        self.free.preload()
        Clock.schedule_interval(self._watch, .5)
        self.apply_mode()

    # ------------------------------------------------------------------ toques
    def on_touch_down(self, touch):
        self._last = time.monotonic()
        self._down = touch.pos
        m = self.free
        if m.opacity and not self._job:
            if m.collide_point(*touch.pos):
                self.react("celebra")
            elif m.pose == "duerme":
                self._live(.4)                 # despierta
        return False                           # lo de abajo siempre recibe el toque

    def on_touch_move(self, touch):
        if self.free.opacity and not self._job and abs(touch.y - self._down[1]) > dp(16):
            self._vanish()                     # se desliza la pantalla: vuelve cuando se detenga
            self._live(1.3)
        return False

    def on_touch_up(self, touch):
        return False

    # ------------------------------------------------------------------ dónde estamos
    @property
    def screen(self) -> str:
        return self.sm.current if self.sm is not None else ""

    def roams(self) -> bool:
        return mode() == "siempre" and self.screen not in BUSY

    def apply_mode(self):
        self._cancel_life()
        if self.roams():
            self._live(.2)
        elif not self._job:
            self._leave(self.free)
        if mode() == "nunca":
            self.finish()
            for m in (self.free, self.guest):
                self._halt(m)
                m.opacity = 0

    def on_screen(self, name: str):
        if self._job and name != self._job[3]:      # ya se entró al módulo (o se volvió atrás)
            self._drop()
        self._leave(self.guest)
        self._vanish()                              # otra pantalla: otros espacios vacíos
        if self.roams():
            self._live(.9)

    def crop_changed(self):
        """Otro cultivo: sale su mascota y saluda."""
        self.free.set("saluda")
        self.free.preload()
        self._vanish()
        self._live(.8)

    # ------------------------------------------------------------------ reaccionar
    def react(self, pose: str):
        """Un gesto en el lugar, sin palabras (solo si está a la vista y sin trabajo)."""
        m = self.free
        if m.opacity < .5 or self._job:
            return
        self._halt(m)
        m.set(pose)
        self.hop(m)
        self._live(2.2)

    # ------------------------------------------------------------------ moverse
    def hop(self, m):
        Animation.cancel_all(m, "sx", "sy", "lift")
        (Animation(sx=1.06, sy=.92, d=.08) + Animation(sx=.96, sy=1.06, lift=dp(14), d=.14, t="out_quad")
         + Animation(sx=1, sy=1, lift=0, d=.18, t="in_quad")).start(m)

    def walk(self, m, x, y, d, done=None):
        """Camina hasta (x, y) en d segundos, alternando los dos pasos con un saltito."""
        Animation.cancel_all(m)
        m.sx = m.sy = 1
        m.lift = 0
        if abs(x - m.x) > dp(4):
            m.face = 1 if x > m.x else -1
        x0, y0, t0 = m.x, m.y, time.monotonic()
        if getattr(m, "_andar", None) is not None:
            m._andar.cancel()
        beat = .1 if d < 1 else .2

        def step(*_):
            t = time.monotonic() - t0
            k = min(1, t / d)
            m.set("paso1" if int(t / beat) % 2 else "paso2")
            m.lift = dp(5) * abs(1 - 2 * ((t / beat) % 1))
            m.pos = (x0 + (x - x0) * k, y0 + (y - y0) * k)
            if k >= 1:
                m._andar.cancel()
                m._andar = None
                m.lift = 0
                if done:
                    done()
        m._andar = Clock.schedule_interval(step, 1 / 40)

    def _halt(self, m):
        if getattr(m, "_andar", None) is not None:
            m._andar.cancel()
            m._andar = None
        Animation.cancel_all(m)
        m.sx = m.sy = 1
        m.lift = 0

    def _leave(self, m):
        """Sale por el borde más cercano."""
        if m.opacity < .5:
            return
        x = -m.width - dp(8) if m.center_x < self.width / 2 else self.width + dp(8)
        self.walk(m, x, m.y, .45, lambda: setattr(m, "opacity", 0))

    # ------------------------------------------------------------------ la mascota libre
    def _cancel_life(self):
        if self._life_ev is not None:
            self._life_ev.cancel()
            self._life_ev = None

    def _live(self, wait):
        self._cancel_life()
        self._life_ev = Clock.schedule_once(self._next, wait)

    def _vanish(self):
        m = self.free
        self._cancel_life()
        self._halt(m)
        self._lane = None
        if m.opacity:
            Animation(opacity=0, d=.15).start(m)

    def _next(self, *_):
        m = self.free
        if self._job or not self.roams():
            return
        busy = self.boxes()
        lane = self._lane
        if busy is None:                            # un diálogo o el teclado encima
            self._vanish()
            self._live(1.5)
            return
        if lane and (self._turns <= 0 or self._covers(busy, lane, m)):
            lane = None
        if lane is None:
            lane = self.pick_lane(busy)
            if lane is None:                        # no cabe en ningún lado: no aparece
                self._vanish()
                self._live(4)
                return
            self._halt(m)
            h, lane = lane
            m.size = (h * W, h)
            m.pos = (random.uniform(lane[0], lane[1] - m.width), lane[2])
            m.opacity, m.face = 0, 1
            m.set("saluda")
            Animation(opacity=1, d=.25).start(m)
            self.hop(m)
            self._lane, self._turns = lane, random.randint(3, 5)
            self._live(2.4)
            return
        if time.monotonic() - self._last > SLEEP_S:  # duerme hasta el próximo toque
            self._halt(m)
            m.set("duerme")
            return
        self._turns -= 1
        x = random.uniform(lane[0], lane[1] - m.width)
        if abs(x - m.x) < dp(14):
            self._rest()
        else:
            self.walk(m, x, m.y, max(.5, abs(x - m.x) / dp(80)), self._rest)

    def _rest(self):
        m = self.free
        m.face = 1
        m.set(random.choice(("quieta", "quieta", "saluda", "piensa")))
        if m.pose != "quieta":
            self.hop(m)
        self._live(random.uniform(4, 7))

    def boxes(self):
        """Lo que no se debe tapar ahora, o None si no es momento (diálogo, teclado, armándose)."""
        if Window.keyboard_height > dp(80):
            return None
        root = self.sm.current_screen
        if root is None or any(t.pop < .99 for t in getattr(root, "tiles", ())):
            return None                             # las tarjetas aún se están desplegando
        for w in Window.children:
            if isinstance(w, ModalView):
                return None
        return occupied(root, self.width * self.height)

    def _watch(self, *_):
        """Dos veces por segundo, mientras está despierta: si algo nuevo quedó debajo, se corre."""
        m = self.free
        if self._job or not self._lane or m.opacity < .5 or m.pose == "duerme":
            return
        busy = self.boxes()
        if busy is None or self._covers(busy, (m.x + dp(3), m.right - dp(3), m.y), m):
            self._vanish()
            self._live(.4)

    @staticmethod
    def _covers(boxes, lane, m) -> bool:
        return any(b[0] < lane[1] and b[2] > lane[0] and b[1] < lane[2] + m.height and b[3] > lane[2] for b in boxes)

    def pick_lane(self, boxes):
        """(alto, franja): en el mayor tamaño que quepa, prefiriendo las franjas largas."""
        for size in SIZES:
            h = dp(size)
            lanes = free_lanes(boxes, self.width, self.height, h, dp(6), h * W)
            if lanes:
                return h, random.choices(lanes, [ln[1] - ln[0] for ln in lanes])[0]
        return None

    # ------------------------------------------------------------------ abrir un ícono
    def open_with(self, tile, key, action) -> bool:
        """Lleva al personaje hasta la tarjeta, la abre y recién entonces entra al módulo."""
        if self._job:                               # segundo toque: entra ya (al que se tocó)
            same = self._job[0] is tile
            self.finish(run=same)
            if same:
                return True
        if mode() == "nunca" or key not in OPENERS:
            return False
        who, gesture = OPENERS[key]
        m = self.free if who == "cultivo" else self.guest
        self._cancel_life()
        self._halt(m)
        self._lane = None
        if m is self.guest and (m.who != who or m.opacity < .5):
            m.who, m.opacity = who, 0
        icon = tile.icon
        ix, iy = icon.to_window(icon.x, icon.y)
        side = 1 if ix > m.width * .72 else -1      # del lado donde cabe, con las manos en el borde
        x = ix - m.width * .8 if side > 0 else ix + icon.width - m.width * .2
        if m.opacity < .5:
            m.set("paso1")
            m.pos = (-m.width if side > 0 else self.width, iy)
            m.opacity = 1
        if m is self.free:
            m.size = (dp(72) * W, dp(72))
        self._job = job = [tile, action, [], self.screen]

        def later(fn, wait):
            job[2].append(Clock.schedule_once(lambda *_: self._job is job and fn(), wait))

        def grab():
            m.face = side
            m.set("agarra")
            later(pull, .04)

        def pull():
            m.set(gesture)
            tile.frame(1)
            Animation(sx=.95, sy=1.04, d=.05).start(m)
            later(opened, .07)

        def opened():
            m.sx = m.sy = 1
            tile.frame(2)
            m.set("celebra")
            self.hop(m)
            later(self.finish, .06)
        self.walk(m, x, iy, .16, lambda: self._job is job and grab())
        return True

    def _drop(self):
        job, self._job = self._job, None
        for ev in job[2] if job else ():
            ev.cancel()
        return job

    def finish(self, run=True):
        """Entra al módulo de la apertura en curso (una sola vez)."""
        job = self._drop()
        if job is None:
            return
        self._halt(self.free)
        self._halt(self.guest)
        if not run:
            job[0].frame(0)
            return
        here = self.screen
        job[1]()

        def after(*_):                              # si no cambió de pantalla (un aviso, un permiso…)
            if self.screen == here and not self._job:
                job[0].frame(0)
                self._leave(self.guest)
                self.apply_mode()
        Clock.schedule_once(after, 1.6)


_layer: AssistantLayer | None = None


def install(app) -> AssistantLayer:
    """Pone la capa sobre la app y escucha los cambios de pantalla."""
    global _layer
    if _layer is None:
        _layer = AssistantLayer(app.sm)
        Window.add_widget(_layer)
        app.sm.bind(current=lambda sm, name: _layer.on_screen(name))
    return _layer


def layer() -> AssistantLayer | None:
    return _layer


def open_with(tile, key, action) -> bool:
    """True si un personaje se encarga de abrir la tarjeta (y de llamar a action)."""
    if _layer is None:
        return False
    try:
        return _layer.open_with(tile, key, action)
    except Exception as exc:  # noqa: BLE001 - un dibujo nunca impide entrar a un módulo
        import crashguard
        crashguard.quiet(exc, "personaje: abrir")
        _layer._drop()
        return False


def react(text: str) -> None:
    """La app avisó algo: la mascota celebra o se queda pensando (sin palabras)."""
    if _layer is None:
        return
    t = text.lower()
    if any(k in t for k in ("no se pudo", "error", "falta", "sin conexión", "no hay")):
        _layer.react("piensa")
    elif any(k in t for k in ("guardad", "listo", "al día", "complet", "sincroniz")):
        _layer.react("celebra")
