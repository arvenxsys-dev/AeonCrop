"""
Seguimiento GPS: se elige el ensayo y se camina (o se va en la máquina) con el mapa satelital a pantalla
completa. La pantalla dice dónde se está (tratamiento, repetición, testigo o borde) y suena y vibra al pasar
de una parcela a otra. El mapa se mueve libre: dos dedos para acercar (mucho más que en el resto de la app),
un dedo para correrlo, y el botón de la mira lo mantiene centrado en uno.

Marcar inicios, fines y tratamientos para ubicar el ensayo no se hace aquí: está en Mapa de ensayos ›
Ajustar con GPS (ui/gps_fit_ui.py).

Para acercar más que la imagen de Esri, el botón de capas prueba la imagen de Mapbox (con la clave propia de
la persona, guardada solo en el teléfono).
"""
from __future__ import annotations

import math

from kivy.clock import Clock
from kivy.metrics import dp
from kivymd.uix.boxlayout import MDBoxLayout

import geo
import perf
import trial_design as T
from ui import theme
from ui import zone_alerts as Z
from ui.gps_fit_ui import GpsMap
from ui.plantas_ui import PlMapScreen, _screen, app, lbl, pills_row
from ui.theme import c
from ui.trial_map_ui import _store, field_rows, in_predio, predios, to_plan

GREEN = "#1F3B2D"
BERRY = "#A8184A"


class FollowMap(GpsMap):
    """El mapa del seguimiento: zoom mucho más profundo y aviso cuando la persona lo mueve con el dedo."""
    MAX_ZOOM = 120.0
    SAT_EXTRA = 3                 # hasta 8 veces el nivel más fino de la imagen (se amplía)
    on_user_move = None

    def on_touch_move(self, touch):
        r = super().on_touch_move(touch)
        if self.on_user_move and touch.grab_current is self and abs(touch.dx) + abs(touch.dy) > 1:
            self.on_user_move()
        return r


class GpsTrackScreen(PlMapScreen):
    predio_i = 0
    uid = ""
    _alerts = Z.Alerts()

    def on_pre_enter(self, *_):
        self.title = "Seguimiento GPS"
        self.actions = [["fit-to-screen-outline", lambda x: self.show_trial(), "Ver el ensayo"]]
        self.me = None
        self.follow = False
        self._auto = False
        self.layer = "sat"
        self._zones = self._zones_prev = None
        self.build()
        self.start_gps()

    def on_enter(self, *_):
        if Z.prefs()["on"]:
            Z.keep_awake(True)                    # con la pantalla apagada no hay avisos

    def on_leave(self, *_):
        self.stop_gps()
        Z.keep_awake(False)

    # ----------------------------------------------------------- GPS
    def start_gps(self):
        self.stop_gps()

        def go(ok):
            if not ok:
                self._status("Sin permiso de ubicación: actívelo para la app en Ajustes.")
                return
            if app().sm.current_screen is not self and self.parent is None:
                return                            # se salió mientras se pedía el permiso
            self._stream = geo.LocationStream(self.on_fix, lambda msg: self._status(msg))
            self._stream.start()
            if not geo.IS_ANDROID:
                self._status("El GPS funciona en el teléfono. Aquí puede mirar el mapa y los avisos de prueba.")
        geo.request_location_permission(go)

    def stop_gps(self):
        st = getattr(self, "_stream", None)
        if st:
            st.stop()
        self._stream = None

    def on_fix(self, lat, lon, acc, t=None):
        if not getattr(self, "map", None):
            return
        self.me = (lat, lon, acc)
        if not getattr(self._stream, "rough", False):
            self._zone_fix(lat, lon, acc)
        if not self._auto and acc <= 100 and self._away_m() < 300:
            self._auto = True                    # primera lectura buena en el predio: se acerca y queda centrado en uno
            self.follow = False
            self.toggle_follow()
        if self.follow and acc <= 100:
            self._center_on_me()
        else:
            self.map.set_gps(me=self.me)
        self._status()

    def _zone_fix(self, lat, lon, acc):
        """Una lectura del GPS: en qué parcela se está y, si cambió, suena y vibra."""
        if getattr(self, "_zones", None) is None:
            shapes = [(sh, poly) for uid, sh, poly, _d in self.map._shapes if uid == self.uid]
            self._zones = Z.ZoneTracker(shapes, T.normalize(self.d)) if shapes else False
            if self._zones:
                self._zones.seguir(self._zones_prev)
        if not self._zones:
            return
        x, y = to_plan(self.p["plan"], lat, lon)
        aviso = self._zones.actualizar(x, y, acc)
        z = self._zones
        self.where.text = ("[b]" + z.nombre(z.actual) + "[/b]") if not z.sin_dato else "Buscando en qué parcela estás…"
        if not aviso:
            return
        pr = Z.prefs()
        if pr["on"] and not aviso["callar"]:
            self._alerts.fire(aviso["tipo"], pr["sound"], pr["vibrate"])
        if pr["on"]:
            self.where_note.text = aviso["texto"]

    def _away_m(self) -> float:
        """Metros desde mi posición hasta el borde del plano del predio (0 = adentro)."""
        plan = self.p["plan"]
        x, y = to_plan(plan, *self.me[:2])
        return math.hypot(max(0, -x, x - plan["w"]), max(0, -y, y - plan["h"]))

    def _status(self, msg=None):
        w = getattr(self, "gps_lbl", None)
        if w is None:
            return
        if msg:
            w.text = msg
        elif not self.me:
            w.text = "Buscando satélites… (al aire libre, lejos de techos)"
        else:
            acc = self.me[2]
            col = "#2E7D5B" if acc <= 4 else ("#C77D00" if acc <= 10 else "#C0392B")
            w.text = f"GPS [color={col}]±{acc:.1f} m[/color]"

    # ----------------------------------------------------------- armado
    def designs(self):
        out = []
        for d in _store().all():
            if T.is_sectors(d) or not d.get("rows"):
                continue
            if in_predio(d, self.p) or d.get("gps"):
                out.append(d)
        return out

    def build(self):
        top, stage, sheet = self.ids.top, self.ids.stage, self.ids.sheet
        for w in (top, stage, sheet):
            w.clear_widgets()
        self.map = None
        self.gps_lbl = None
        self.preds = predios()
        if not self.preds:
            sheet.add_widget(lbl("No hay predios con mapa satelital en el teléfono.", 14, True))
            return
        self.p = self.preds[min(self.predio_i, len(self.preds) - 1)]
        ds = self.designs()
        if len(self.preds) > 1:
            top.add_widget(pills_row([(x["name"], lambda i=i: self.set_predio(i), x is self.p, None, GREEN)
                                      for i, x in enumerate(self.preds)], 34))
        if not ds:
            sheet.add_widget(lbl("Este predio no tiene diseños de ensayo por hileras.", 14, True))
            return
        self.d = next((d for d in ds if d["uid"] == self.uid), ds[0])
        self.uid = self.d["uid"]
        top.add_widget(pills_row([(d["name"], lambda u=d["uid"]: self.set_design(u), d["uid"] == self.uid, None, BERRY)
                                  for d in ds], 34))
        from ui.gps_fit_ui import estado
        perf.note("gps.abre seguimiento", estado(self.d))
        self.map = FollowMap(self.p["plan"], lambda *_: None, size_hint=(1, 1), pos_hint={"x": 0, "y": 0})
        self.map.rows_by_key = field_rows(self.p["code"])
        self.map.on_user_move = self._stop_following
        self.map.sat_layer = self.layer
        d = T.normalize(self.d)
        self.map.trials = [(d, d["geo"])]
        self.map.chosen = self.uid
        stage.add_widget(self.map)
        self._buttons(stage)
        self._sheet(sheet)
        self._zones = self._zones_prev = None      # otro ensayo: los avisos parten de cero
        Clock.schedule_once(lambda *_: self.show_trial(animate=False), 0)

    def _buttons(self, stage):
        from kivymd.uix.button import MDIconButton
        self._fabs = {}
        specs = (("plus", lambda: self.zoom(1.6)), ("minus", lambda: self.zoom(1 / 1.6)),
                 ("crosshairs-gps", self.toggle_follow), ("layers-outline", self.pick_layer))
        for i, (icon, cb) in enumerate(specs):
            b = MDIconButton(icon=icon, pos_hint={"right": .985, "top": .97 - i * .115}, size_hint=(None, None),
                             size=(dp(46), dp(46)), theme_icon_color="Custom", icon_color=c(GREEN),
                             md_bg_color=c("#FFFFFF", .92))
            b.bind(on_release=lambda *_, f=cb: f())
            stage.add_widget(b)
            self._fabs[icon] = b
        self._paint_fabs()

    def _paint_fabs(self):
        b = self._fabs["crosshairs-gps"]
        b.md_bg_color = c(GREEN) if self.follow else c("#FFFFFF", .92)
        b.icon_color = c("#FFFFFF") if self.follow else c(GREEN)

    def _sheet(self, sheet):
        self.where = lbl("Buscando en qué parcela estás…", 20, False, theme.INK)
        self.where.markup = True
        self.where_note = lbl("", 12.5, False, theme.MUTED)
        self.gps_lbl = lbl("Buscando satélites…", 13, True, GREEN)
        self.gps_lbl.markup = True
        for w in (self.where, self.where_note, self.gps_lbl):
            sheet.add_widget(w)
        self.pref_box = MDBoxLayout(orientation="vertical", adaptive_height=True, spacing=dp(2))
        sheet.add_widget(self.pref_box)
        self._prefs()
        self.credit = lbl("", 10, False, theme.MUTED)
        sheet.add_widget(self.credit)
        self._credit()

    def _prefs(self):
        pr = Z.prefs()
        self.pref_box.clear_widgets()

        def toggle(key):
            Z.set_pref(key, not Z.prefs()[key])
            Z.keep_awake(Z.prefs()["on"])
            self._prefs()
        self.pref_box.add_widget(pills_row(
            [("Avisos: " + ("sí" if pr["on"] else "no"), lambda: toggle("on"), pr["on"], 110, GREEN),
             ("Sonido", lambda: toggle("sound"), pr["sound"], 90, GREEN),
             ("Vibración", lambda: toggle("vibrate"), pr["vibrate"], 100, GREEN),
             ("Probar", self._test_alert, False, 80, GREEN)], 34))

    def _test_alert(self):
        pr = Z.prefs()
        for i, tipo in enumerate(("entra", "cambia", "borde")):
            Clock.schedule_once(lambda *_, t=tipo: self._alerts.fire(t, pr["sound"], pr["vibrate"]), i * 1.4)
        if not (pr["sound"] or pr["vibrate"]):
            app().toast("Active el sonido o la vibración")
        elif not Z.IS_ANDROID:
            app().toast("El sonido y la vibración funcionan en el teléfono")

    def _credit(self):
        self.credit.text = geo.MBX_CREDIT if self.layer == "mbx" else geo.SAT_CREDIT

    # ----------------------------------------------------------- mapa
    def set_predio(self, i):
        self.predio_i = i
        self.uid = ""
        self.build()
        self.start_gps()

    def set_design(self, uid):
        self.uid = uid
        self.build()

    def _box(self, pts, pad):
        xy = [to_plan(self.p["plan"], la, lo) for la, lo in pts]
        xs, ys = [p[0] for p in xy], [p[1] for p in xy]
        return min(xs) - pad, min(ys) - pad, max(xs) + pad, max(ys) + pad

    def show_trial(self, animate=True):
        b = self.map.bounds_of(self.uid) if self.map else None
        if b:
            self.follow = False
            self._paint_fabs()
            self.map.focus_box(b[0] - 12, b[1] - 12, b[2] + 12, b[3] + 12, fill=.85, animate=animate)

    def zoom(self, k):
        if self.map:
            self.map._zoom_at(k, self.map.center)

    def _stop_following(self):
        if self.follow:
            self.follow = False
            self._paint_fabs()

    def toggle_follow(self):
        self.follow = not self.follow
        self._paint_fabs()
        if self.follow:
            if not self.me:
                app().toast("Aún no hay señal GPS")
                self.follow = False
                self._paint_fabs()
                return
            if self.map.zoom < 6:                 # muy lejos para caminar: se acerca
                self.map._zoom_at(6 / self.map.zoom, self.map.center)
            self._center_on_me()

    def _center_on_me(self):
        """Deja mi posición al centro del mapa, sin cambiar el zoom."""
        m = self.map
        px, py = to_plan(self.p["plan"], *self.me[:2])
        mw, mh = m._dims()
        s = m._base() * m.zoom
        m._pan[0] = -(px - mw / 2) * s
        m._pan[1] = -(py - mh / 2) * s
        m.set_gps(me=self.me, goal=False)         # redibuja con el nuevo centro
        m._redraw()

    # ----------------------------------------------------------- imagen satelital
    def pick_layer(self):
        """Cambia entre Esri y Mapbox. Mapbox pide la clave una sola vez."""
        if self.layer == "mbx":
            self._set_layer("sat")
        elif geo.mapbox_key():
            self._set_layer("mbx")
        else:
            self._ask_key()

    def _set_layer(self, layer):
        self.layer = layer
        self.map.sat_layer = layer
        self.map._redraw()
        self._credit()
        app().toast("Imagen: " + ("Mapbox (más zoom)" if layer == "mbx" else "Esri"))

    def _ask_key(self):
        from kivymd.uix.textfield import MDTextField
        from ui.common import form_dialog
        from platform_utils import global_set
        box = MDBoxLayout(orientation="vertical", adaptive_height=True, spacing=dp(8))
        box.add_widget(lbl("Mapbox da imagen satelital más fina para acercar mucho. Cree una cuenta gratis en "
                           "mapbox.com, copie su «Default public token» (empieza con pk.) y péguelo aquí. "
                           "Queda solo en este teléfono.", 12.5, False, theme.MUTED))
        field = MDTextField(hint_text="Clave pk.…", mode="rectangle", size_hint_y=None, height=dp(56))
        box.add_widget(field)

        def ok(_content):
            key = (field.text or "").strip()
            if not key.startswith("pk."):
                app().toast("La clave pública empieza con «pk.»")
                return False
            global_set("mapbox_key", key)
            self._set_layer("mbx")
            return True
        form_dialog("Clave de Mapbox", box, ok, "USAR")


def open_gps(uid: str = ""):
    _screen(GpsTrackScreen, "gps_ensayos")
    scr = app().sm.get_screen("gps_ensayos")
    if uid:
        scr.uid = uid
    app().go("gps_ensayos")

