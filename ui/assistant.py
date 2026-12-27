"""
Personajes de AeonCrop: la mascota del cultivo (Rubi, Fragi, Blu…), Crono y Kairo.

* La mascota del cultivo anda libre: camina, descansa donde menos tape, saluda, piensa y,
  si nadie toca la pantalla por un rato, se duerme (sin moverse no gasta batería).
* Al tocar un ícono «vivo» del inicio, el que corresponde corre hasta él, lo agarra y lo
  abre; recién entonces entra al módulo (menos de un segundo; otro toque entra de inmediato).
* La primera vez que se entra a una pantalla dice una frase corta.

Nunca atrapa un toque: lo que está debajo siempre se puede usar (salvo el toque que cierra
su globo). Modo (Ajustes): «siempre» (por defecto), «tocar» (solo al tocar) o «nunca».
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
from kivy.graphics import Color, PopMatrix, PushMatrix, Rectangle, RoundedRectangle, Scale
from kivy.metrics import dp
from kivy.properties import NumericProperty
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.label import Label
from kivy.uix.widget import Widget

from platform_utils import global_get, global_set, resource_path
from ui import theme

MODES = {"siempre": ("Libres por la pantalla", "Pasean, descansan y abren los íconos que tocas"),
         "tocar": ("Solo al tocar", "Vienen a abrir el ícono y se van"),
         "nunca": ("Nunca", "Sin personajes: los íconos abren al instante")}
NAMES = {"crono": "Crono", "kairo": "Kairo"}
COLORS = {"crono": "#C02058", "kairo": "#3B4A9E", "cultivo": "#A8184A"}
POSES = ("quieta", "paso1", "paso2", "salta", "agarra", "tira", "apunta", "levanta",
         "saluda", "celebra", "piensa", "duerme")
W, H = 300 / 275, 1.0                 # proporción de los dibujos
SLEEP_S = 40                          # sin toques por este rato: se duerme
# tarjeta del inicio -> (quién la abre, con qué gesto)
OPENERS = {"feno": ("cultivo", "levanta"), "nb": ("cultivo", "tira"), "yield": ("cultivo", "levanta"),
           "plantas": ("cultivo", "tira"), "cosecha": ("cultivo", "tira"), "quick": ("cultivo", "apunta"),
           "timeline": ("crono", "tira"), "diseno": ("kairo", "tira"), "mapa": ("kairo", "tira"),
           "gps": ("kairo", "apunta"), "scout": ("kairo", "tira"), "ia": ("kairo", "apunta"),
           "iaplus": ("kairo", "apunta")}
# Pantallas donde se trabaja con precisión: ahí no pasea (dice su frase y se va).
BUSY = {"launch", "onboarding", "measure", "observation", "rapidos_ensayo", "diseno", "mapa_ensayos",
        "gps_ensayos", "ailab", "camera", "aeonlab"}

# pantalla -> (personaje, frase). «cultivo» = la mascota del cultivo elegido.
TIPS = {
    "crops": ("kairo", "¡Hola! Arriba eliges el cultivo; toca cualquier módulo para empezar."),
    "gps_ensayos": ("kairo", "Quédate quieto en cada punto: yo promedio el GPS."),
    "start": ("cultivo", "¿Salimos al campo? Aquí están tus módulos."),
    "home": ("cultivo", "Elige la parcela y toma canopia y detalle."),
    "observation": ("cultivo", "Canopia y detalle; yo renombro las fotos."),
    "measure": ("cultivo", "Planilla lista: toca una celda y anota."),
    "rapidos": ("cultivo", "Elige un ensayo, toca una parcela y anota: ¡rápido!"),
    "rapidos_ensayo": ("cultivo", "Arriba eliges qué dato anotas y el día."),
    "plantas": ("cultivo", "Cada planta con su ficha y su historia."),
    "notebook": ("cultivo", "Anota lo que viste; yo te guardo la hoja."),
    "variety": ("cultivo", "Todo lo de esta variedad, semana a semana."),
    "cosecha": ("crono", "La máquina vuelve cada 2 a 3 días; yo llevo la cuenta."),
    "cosecha_sitio": ("crono", "Marca cuándo pasó y cuántos kilos salieron."),
    "timeline": ("crono", "Mira cómo avanzó cada variedad en la temporada."),
    "yield": ("crono", "Vamos a ver cuánto rindió cada pasada."),
    "heatmap": ("crono", "Toda la temporada de un vistazo."),
    "disenos": ("kairo", "Trazo el plano: tratamientos, bloques y bordes."),
    "diseno": ("kairo", "Toca una parcela para cambiarla."),
    "mapa_ensayos": ("kairo", "Cada ensayo sobre sus hileras reales."),
    "scout": ("kairo", "A buscar plagas, enfermedades y malezas."),
    "ailab": ("kairo", "Enséñame con tus fotos y aprendo."),
    "aeonlab": ("kairo", "Este es nuestro laboratorio: aquí probamos ideas nuevas."),
    "settings": ("kairo", "Aquí cambias colores, íconos y a nosotros."),
}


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


def name_for(who: str) -> str:
    if who in NAMES:
        return NAMES[who]
    import crops
    return crops.mascot(theme.crop_id)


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


class Bubble(Label):
    def __init__(self, **kw):
        super().__init__(markup=True, font_size="13.5sp", color=theme.c("#2A1520"),
                         size_hint=(None, None), halign="left", valign="middle",
                         padding=(dp(12), dp(8)), **kw)
        self.text_size = (dp(210), None)
        self.bind(texture_size=lambda *_: setattr(self, "size", self.texture_size))
        with self.canvas.before:
            Color(1, 1, 1, .97)
            self._bg = RoundedRectangle(radius=[dp(14)])
        self.bind(pos=self._bgupd, size=self._bgupd)

    def _bgupd(self, *_):
        self._bg.pos, self._bg.size = self.pos, self.size


class AssistantLayer(FloatLayout):
    """Capa transparente sobre toda la app, con la mascota libre y la que viene a ayudar."""

    def __init__(self, sm=None, **kw):
        super().__init__(size=Window.size, **kw)
        Window.bind(size=lambda w, s: setattr(self, "size", s))
        self.sm = sm
        self.seen: set[str] = set()
        self.free = Mascot("cultivo")
        self.guest = Mascot("kairo", h=dp(80))
        self.bubble = Bubble(opacity=0)
        for w in (self.free, self.guest, self.bubble):
            self.add_widget(w)
        self.speaker = None
        self._life_ev = self._hide_ev = None
        self._job = None                       # apertura en curso: [tarjeta, acción, eventos]
        self._last = time.monotonic()
        self.free.preload()
        self.apply_mode()

    # ------------------------------------------------------------------ toques
    def on_touch_down(self, touch):
        self._last = time.monotonic()
        if self.free.pose == "duerme" and self.free.opacity:
            self._live(.4)                     # despierta
        who = self.speaker
        if self.bubble.opacity > .5 and who is not None and who.collide_point(*touch.pos):
            self.quiet()
            return True
        if self.free.opacity and self.free.collide_point(*touch.pos) and not self._job:
            self.free.set("celebra")
            self.hop(self.free)
        return False                           # lo de abajo siempre recibe el toque

    def on_touch_move(self, touch):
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
            self.bubble.opacity, self.speaker = 0, None

    def on_screen(self, name: str):
        if self._job and name != self._job[3]:      # ya se entró al módulo (o se volvió atrás)
            self._drop()
        self.quiet()                                # la frase era de la pantalla anterior
        if mode() == "nunca" or name not in TIPS or name in self.seen:
            return
        if name == "crops" and theme.layout == "campo":      # taparía la ficha del mapa
            return
        self.seen.add(name)
        who, text = TIPS[name]
        Clock.schedule_once(lambda *_: self.screen == name and not self._job and self.say(who, text), .5)

    def crop_changed(self):
        """Otro cultivo: sale su mascota y saluda."""
        self.free.set("saluda")
        self.free.preload()
        if self.free.opacity:
            self.hop(self.free)

    # ------------------------------------------------------------------ hablar
    def say(self, who: str, text: str, duration: float = 4.2):
        if mode() == "nunca":
            return
        m = self.free if who == "cultivo" and self.roams() else self.guest
        self._cancel_life()
        if m is self.guest:
            m.who = who
            m.set("saluda")
        x, y = self.width - m.width - dp(10), dp(112)
        if m.opacity < .5:
            m.pos = (self.width + dp(10), y)
            m.opacity = 1

        def there():
            m.face = 1
            m.set("saluda")
            self.hop(m)
        self.walk(m, x, y, .5, there)
        self.speaker, b = m, self.bubble
        b.text = f"[b][color={COLORS[who]}]{name_for(who)}:[/color][/b] {text}"
        b.texture_update()
        b.size = b.texture_size
        b.pos = (max(dp(10), x - b.width + dp(40)), y + m.height + dp(4))
        Animation.cancel_all(b)
        b.opacity = 0
        Animation(opacity=1, d=.25).start(b)
        if self._hide_ev is not None:
            self._hide_ev.cancel()
        self._hide_ev = Clock.schedule_once(lambda *_: self.quiet(), duration)

    def quiet(self):
        if self._hide_ev is not None:
            self._hide_ev.cancel()
            self._hide_ev = None
        Animation.cancel_all(self.bubble)
        self.bubble.opacity = 0
        self.speaker = None
        if not self._job:
            self._leave(self.guest)
            self.apply_mode()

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

    def _next(self, *_):
        m = self.free
        if self._job or self.speaker is m or not self.roams():
            return
        if Window.keyboard_height > dp(80):         # escribiendo: no estorba
            self._leave(m)
            self._live(3)
            return
        idle = time.monotonic() - self._last
        if m.opacity < .5:
            m.pos = (random.choice((-m.width, self.width)), self.spot()[1])
            m.opacity = 1
        elif idle > SLEEP_S:                        # duerme hasta el próximo toque
            self._halt(m)
            m.set("duerme")
            return
        x, y = self.spot()
        dist = ((x - m.x) ** 2 + (y - m.y) ** 2) ** .5
        self.walk(m, x, y, max(.6, dist / dp(95)), self._rest)

    def _rest(self):
        m = self.free
        m.set(random.choice(("quieta", "quieta", "saluda", "piensa")))
        if m.pose != "quieta":
            self.hop(m)
        self._live(random.uniform(4, 8))

    def spot(self):
        """Un lugar para descansar: en el inicio, donde menos tape; en el resto, abajo."""
        m = self.free
        if self.screen != "crops" or theme.layout == "campo":
            return random.uniform(dp(8), self.width - m.width - dp(8)), dp(84)
        home, boxes = self.sm.current_screen, []
        parts = [getattr(home, n) for n in ("hi", "week", "crop_btn", "weekbar", "account") if hasattr(home, n)]
        for w in getattr(home, "tiles", []):
            parts += [w.icon, w.lbl]
        for part in parts:
            x, y = part.to_window(part.x, part.y)
            boxes.append((x, y, x + part.width, y + part.height))
        best, low = (dp(8), dp(84)), None
        for _ in range(50):
            x = random.uniform(dp(4), self.width - m.width - dp(4))
            y = random.uniform(dp(20), self.height - m.height - dp(70))
            cover = sum(max(0, min(x + m.width, b[2]) - max(x, b[0])) * max(0, min(y + m.height, b[3]) - max(y, b[1]))
                        for b in boxes)
            if low is None or cover < low:
                best, low = (x, y), cover
                if not cover:
                    break
        return best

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
        self._job = job = [tile, action, [], self.screen]

        def later(fn, wait):
            job[2].append(Clock.schedule_once(lambda *_: self._job is job and fn(), wait))

        def grab():
            m.face = side
            m.set("agarra")
            later(pull, .1)

        def pull():
            m.set(gesture)
            tile.frame(1)
            Animation(sx=.95, sy=1.04, d=.08).start(m)
            later(opened, .17)

        def opened():
            m.sx = m.sy = 1
            tile.frame(2)
            m.set("celebra")
            self.hop(m)
            later(self.finish, .24)
        self.walk(m, x, iy, .3, lambda: self._job is job and grab())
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
