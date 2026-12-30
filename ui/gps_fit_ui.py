"""
Ajustar con GPS (Mapa de ensayos › Ajustar con GPS): caminar el ensayo y marcar con el GPS
dónde empieza y termina cada hilera, sobre la imagen satelital de Esri.

Cada marca promedia muchas lecturas tomadas quieto en el punto (gps_fit.average): con el
teléfono se logra ~1-2 m; con un receptor externo con RTK, centímetros. Las marcas se pueden
volver a tomar, correr a mano de a 10 cm / 50 cm o quitar. Con las marcas se ajusta el
ensayo (posición, rumbo y distancia entre hileras) y cada hilera se estira o acorta entera para
empezar y terminar en sus marcas, sin perder las proporciones; se guarda en el diseño: lo ven el
Mapa de ensayos, la app y la web.
"""
from __future__ import annotations

import copy
import math
import time

from kivy.clock import Clock
from kivy.graphics import Color, Ellipse, Line, PopMatrix, PushMatrix, Rotate
from kivy.properties import NumericProperty
from kivy.metrics import dp
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.label import MDIcon

import gps_fit as G
import perf
import trial_design as T
from ui import theme
from ui.plantas_ui import PlScreen, _screen, app, buttons, card, lbl, pills_row
from ui.theme import c
from ui import gps_walk as W
from ui import zone_alerts as Z
from ui.trial_map_ui import TrialMap, _store, field_rows, in_predio, predios, to_latlon, to_plan

GREEN = "#1F3B2D"
PLACEMENT = ("geo", "row_gap", "field", "map_off")      # lo que cambia al ajustar con las marcas
BERRY = "#A8184A"
BLUE = "#2F7BEA"
MARK_SECS = 30           # tiempo sugerido quieto en cada punto


def compute_fit(d: dict, ends: dict, mode: str = "") -> dict | None:
    """El ajuste del ensayo `d` a sus marcas (sin guardar). ends: dónde están hoy los extremos de las hileras."""
    if not mode:                              # solo inicios: el ensayo entero se corre a ellos
        mode = "rows" if any(k.endswith(":tail") or ":p:" in k for k in G.marks(d)) else "whole"
    # «Todo parejo» en un ensayo sobre las hileras del plano: parte de cómo está dibujado
    one_end = len({k.split(":")[1] for k in G.marks(d)}) == 1
    return G.fit_rows(d, ends=ends) if mode == "rows" else G.fit(placed(d, ends), move_only=bool(ends) and one_end)


def placed(d: dict, ends: dict) -> dict:
    """El diseño con su ubicación actual en «geo» (si sigue las hileras del plano, la de esas)."""
    if d.get("field") and ends:
        cur = G.fit(d, {k: {"lat": p[0], "lon": p[1], "acc": 1.0} for k, p in ends.items()})
        if cur:
            return dict(d, geo=cur["geo"], row_gap=cur["row_gap"])
    return d


def estado(d: dict) -> str:
    """Una línea para el registro de Tiempos: cómo está guardado el ensayo (para saber si algo lo deshizo)."""
    g = d.get("gps") or {}
    geo = d.get("geo") or {}
    return (f"{d.get('name', '?')} · marcas {len(G.marks(d))} · ajuste {'sí' if g.get('fit') else 'no'}"
            f" · sobre hileras del plano {'sí' if d.get('field') else 'no'}"
            + (f" · lat {geo['lat']:.5f} lon {geo['lon']:.5f}" if geo.get("lat") is not None else "")
            + f" · editado {str(d.get('updated', ''))[:19]}")


def pending_fit(d: dict) -> bool:
    """Tiene marcas GPS pero nunca se ajustó a ellas (y la persona no lo deshizo a propósito)."""
    g = d.get("gps") or {}
    return bool(d.get("rows") and G.marks(d) and not g.get("fit") and not g.get("fit_off"))


def remember(d: dict) -> None:
    """Guarda en el propio diseño cómo estaba ubicado antes de ajustarlo (gps["before"]), para poder volver
    aunque se cierre la app."""
    d.setdefault("gps", {})["before"] = {k: copy.deepcopy(d[k]) for k in PLACEMENT if d.get(k) is not None}


def can_restore(d: dict) -> bool:
    g = d.get("gps") or {}
    return bool(g.get("fit") and isinstance(g.get("before"), dict))


def restore(d: dict) -> bool:
    """Vuelve a la ubicación de antes del ajuste; las marcas quedan y no se reajusta solo."""
    if not can_restore(d):
        return False
    g = d["gps"]
    for k in PLACEMENT:
        d.pop(k, None)
    d.update(copy.deepcopy(g.pop("before")))
    g.pop("fit", None)
    g["fit_off"] = True
    return True


def autofit_all() -> int:
    """Ajusta, una vez, los ensayos con marcas GPS que quedaron sin ajustar (el ajuste se había visto pero no
    guardado). Devuelve cuántos. Nunca toca los que la persona dejó «como estaban» a propósito ni los que
    tienen una sola marca (muy poco para mover un ensayo sin preguntar). Se puede volver (remember)."""
    import field_link as F
    st, n, prs = _store(), 0, predios()
    for d in st.all():
        if not pending_fit(d) or len(G.marks(d)) < 2:
            continue
        pred = next((p for p in prs if in_predio(d, p)), None)
        ends = {}
        if d.get("field") and pred:
            pairs = F.row_ends(d, field_rows(pred["code"]))
            ends = {f"{i}:{e}": to_latlon(pred["plan"], *xy) for i, pair in enumerate(pairs or []) for e, xy in zip(G.ENDS, pair)}
        elif not d.get("field"):
            ends = G.current_ends(d)
        r = compute_fit(d, ends)
        if not r or r.get("al_reves"):
            continue
        remember(d)
        G.apply(d, r)
        st.save(T.normalize(d))
        n += 1
    return n


def _acc_color(acc):
    return "#2E9E5B" if acc <= 1.5 else "#D08A2E" if acc <= 3 else "#C0392B"


def _fmt_m(m):
    return f"{m:.1f} m" if m < 100 else f"{m:.0f} m"


AL_REVES = ("Con estas marcas la Hilera 1 queda al este de la última, al revés de lo normal (con el norte "
            "arriba, la Hilera 1 es la más al oeste). Revise que cada marca sea de su hilera y de su extremo; no "
            "se cambió nada solo.")


def fit_warnings(r: dict) -> list[str]:
    """Avisos de un ajuste por revisar antes de guardarlo (no cambian nada solos)."""
    return [t for t in (r.get("warn"), AL_REVES if r.get("al_reves") else None) if t]


# ============================================================================ el mapa
class Arrow(MDIcon):
    """Flecha que apunta a `bearing` grados (0 = arriba, horario): Roboto no trae ↑↗→ y salen cuadros."""
    bearing = NumericProperty(0)

    def __init__(self, **kw):
        super().__init__(icon="arrow-up", **kw)
        with self.canvas.before:
            PushMatrix()
            self._rot = Rotate(angle=0, origin=self.center)
        with self.canvas.after:
            PopMatrix()
        self.bind(bearing=self._turn, center=self._turn)

    def _turn(self, *_):
        self._rot.angle = -self.bearing
        self._rot.origin = self.center


class GpsMap(TrialMap):
    """El Mapa de ensayos con mi posición (y su círculo de precisión) y las marcas GPS."""

    SAT_EXTRA = 2               # acercar hasta 4x el nivel más fino de la imagen satelital (se amplía, queda borroso pero se ve)

    def __init__(self, plan, on_pick, **kw):
        super().__init__(plan, on_pick, **kw)
        self.me = None              # (lat, lon, precisión)
        self.mks = []               # [(lat, lon, texto, color, elegida)]
        self.goal = None            # (lat, lon) donde debería estar el punto que se marca
        self._me_ins = None         # dibujo de mi posición: se mueve sin rehacer el mapa

    def set_gps(self, me=None, mks=None, goal=False):
        if me is not None:
            self.me = me
            if mks is None and goal is False and self._move_me():
                return
        if mks is not None:
            self.mks = mks
        if goal is not False:
            self.goal = goal
        self._redraw()

    def _move_me(self) -> bool:
        """Corre solo mi punto (llega una lectura cada medio segundo). False: hay que dibujar."""
        if self._me_ins is None or self._drawn is None or self._drawn[2] != tuple(self.size) or self.rotate:
            return False
        s, pan, _size = self._drawn             # la escala con que está hecho el dibujo
        mw, mh = self._dims()
        px, py = to_plan(self.plan, *self.me[:2])
        x = self.width / 2 + (px - mw / 2) * s + pan[0]
        y = self.height / 2 + (py - mh / 2) * s + pan[1]
        R = max(dp(6), self.me[2] * s)
        halo, ring, white, dot = self._me_ins
        halo.pos, halo.size = (x - R, y - R), (2 * R, 2 * R)
        ring.circle = (x, y, R)
        white.pos = (x - dp(6), y - dp(6))
        dot.pos = (x - dp(4.5), y - dp(4.5))
        return True

    def _overlay(self, ts):
        super()._overlay(ts)
        self._me_ins = None
        s = self._base() * self.zoom                       # px por metro
        P = lambda lat, lon: ts(*to_plan(self.plan, lat, lon))   # noqa: E731
        if self.goal:
            x, y = P(*self.goal)
            Color(*c("#FFFFFF", .95))
            Line(circle=(x, y, dp(11)), width=dp(1.6), dash_length=dp(4), dash_offset=dp(3))
            Line(points=[x - dp(6), y, x + dp(6), y], width=dp(1.2))
            Line(points=[x, y - dp(6), x, y + dp(6)], width=dp(1.2))
        if self.me:
            lat, lon, acc = self.me
            x, y = P(lat, lon)
            R = max(dp(6), acc * s)
            Color(*c(BLUE, .12))
            halo = Ellipse(pos=(x - R, y - R), size=(2 * R, 2 * R))
            Color(*c(BLUE, .55))
            ring = Line(circle=(x, y, R), width=dp(.8))
            Color(1, 1, 1, .85)
            white = Ellipse(pos=(x - dp(6), y - dp(6)), size=(dp(12), dp(12)))
            Color(*c(BLUE, .9))
            dot = Ellipse(pos=(x - dp(4.5), y - dp(4.5)), size=(dp(9), dp(9)))
            self._me_ins = (halo, ring, white, dot)
        for lat, lon, text, col, sel in self.mks:
            # puntos chicos, para no manchar el dibujo; el nombre solo del elegido o con mucho zoom (si no, se amontonan)
            x, y = P(lat, lon)
            r = dp(4.5) if sel else dp(2.6)
            Color(0, 0, 0, .45)
            Ellipse(pos=(x - r - dp(.8), y - r - dp(.8)), size=(2 * r + dp(1.6), 2 * r + dp(1.6)))
            Color(*c(col))
            Ellipse(pos=(x - r, y - r), size=(2 * r, 2 * r))
            Color(1, 1, 1, .9)
            Line(circle=(x, y, r), width=dp(1 if sel else .6))
            if text and (sel or self.zoom >= 4):
                tex = self._tex(text, 9)
                Color(0, 0, 0, .5)
                from kivy.graphics import Rectangle, RoundedRectangle
                RoundedRectangle(pos=(x + r + dp(2), y - tex.height / 2), size=(tex.width + dp(6), tex.height),
                                 radius=[dp(4)])
                Color(1, 1, 1, 1)
                Rectangle(texture=tex, size=tex.size, pos=(x + r + dp(5), y - tex.height / 2))


# ============================================================================ pantalla
class GpsFitScreen(PlScreen):
    predio_i = 0
    uid = ""

    def on_pre_enter(self, *_):
        self.title = "Ajustar con GPS"
        self.actions = [["crosshairs-gps", lambda x: self.center_me(), "Centrar en mí"],
                        ["fit-to-screen-outline", lambda x: self.show_trial(), "Ver el ensayo"]]
        self.me = None
        self.fixes = []          # lecturas de la marca en curso: (lat, lon, precisión, t)
        self.marking = None      # clave de la marca en curso
        self.preview = None      # resultado del último ajuste
        self.saved = False       # ese ajuste ya quedó guardado en el ensayo
        self._remembered = ""    # ensayo del que ya se guardó, en esta visita, cómo estaba antes de ajustarlo
        self.walk_lbl = None
        self._walk_msg = ""
        self._pending = {}       # marcas del recorrido a las que aún faltan lecturas de después
        self.walk = None         # recorrido por tratamientos en curso: {"row", "skip", "hist"}
        self.recent = []         # lecturas de los últimos segundos (para marcar en movimiento)
        self.sel = ""
        self._centered = False
        self.build()
        self.start_gps()
        if getattr(self, "d", None):
            perf.note("gps.abre ajuste", estado(self.d))
        if getattr(self, "map", None) is not None and pending_fit(getattr(self, "d", None) or {}):
            Clock.schedule_once(lambda *_: self._heal(), .4)

    def _heal(self):
        """Marcas guardadas pero ensayo sin ajustar (se vio el ajuste y no se guardó): se ajusta ahora."""
        if pending_fit(self.d):
            self.do_fit()
            app().toast("Ensayo ajustado con las marcas que ya tenía")

    def on_enter(self, *_):
        if Z.prefs()["on"]:
            Z.keep_awake(True)               # con la pantalla apagada no hay avisos

    def on_leave(self, *_):
        if getattr(self, "_sync_ev", None):
            self._sync_ev.cancel()
            self._sync()                         # lo pendiente sube al salir
        if self.preview and not self.saved:
            app().toast("El ajuste no se guardó: vuelva a «Ajustar» para guardarlo")
        self._walk_flush()
        self.stop_gps()
        Z.keep_awake(False)

    # ----------------------------------------------------------- GPS
    def start_gps(self):
        import geo
        self.stop_gps()

        def go(ok):
            if not ok:
                self.gps_state("Sin permiso de ubicación: actívelo para la app en Ajustes.")
                return
            if app().sm.current_screen is not self and self.parent is None:
                return                        # se salió mientras se pedía el permiso
            self._stream = geo.LocationStream(self.on_fix, lambda msg: self.gps_state(msg))
            self._stream.start()
            if not geo.IS_ANDROID:
                self.gps_state("El GPS funciona en el teléfono. Aquí puede revisar las marcas guardadas.")
        geo.request_location_permission(go)

    def stop_gps(self):
        st = getattr(self, "_stream", None)
        if st:
            st.stop()
        self._stream = None

    def _away_m(self) -> float:
        """Metros desde mi posición hasta el borde del plano del predio (0 = adentro)."""
        plan = self.p["plan"]
        x, y = to_plan(plan, *self.me[:2])
        return math.hypot(max(0, -x, x - plan["w"]), max(0, -y, y - plan["h"]))

    def on_fix(self, lat, lon, acc, t=None):
        if not getattr(self, "map", None):
            return                            # sin predios o sin diseños: no hay mapa
        self.me = (lat, lon, acc)
        if not getattr(self._stream, "rough", False):
            now = t or time.time()
            self.recent = [f for f in self.recent if now - f[3] <= W.KEEP_S + W.DESPUES_S][-60:] + [(lat, lon, acc, now)]
        self._zone_fix(lat, lon, acc)
        self._walk_fix()
        if self.marking and not getattr(self._stream, "rough", False):
            self.fixes.append((lat, lon, acc, t or time.time()))
            self._mark_tick()
        self.map.set_gps(me=self.me)
        self.gps_state()
        if not self._centered and acc <= 100 and self._away_m() < 300:
            self._centered = True             # lejos del predio se queda a la vista el ensayo
            self.center_me()

    # ----------------------------------------------------------- avisos en terreno
    _alerts = Z.Alerts()

    def _zone_fix(self, lat, lon, acc):
        """Una lectura del GPS: en qué parcela se está y, si cambió, suena y vibra."""
        if self.marking or getattr(self._stream, "rough", False) or not getattr(self, "map", None):
            return
        if getattr(self, "_zones", None) is None:
            shapes = [(sh, poly) for uid, sh, poly, _d in self.map._shapes if uid == self.uid]
            self._zones = Z.ZoneTracker(shapes, T.normalize(self.d)) if shapes else False
            if self._zones:
                self._zones.seguir(getattr(self, "_zones_prev", None))
        if not self._zones:
            return
        x, y = to_plan(self.p["plan"], lat, lon)
        aviso = self._zones.actualizar(x, y, acc)
        z = self._zones
        donde = ("Estás en: [b]" + z.nombre(z.actual) + "[/b]") if not z.sin_dato else "Buscando en qué parcela estás…"
        if self.zone_lbl is not None:
            self.zone_lbl.text = donde
        if getattr(self, "walk_zone", None) is not None and self.walk:
            self.walk_zone.text = donde + (f"\n{self._walk_msg}" if self._walk_msg else "")
        if not aviso:
            return
        pr = Z.prefs()
        if pr["on"] and not aviso["callar"]:
            self._alerts.fire(aviso["tipo"], pr["sound"], pr["vibrate"])
        if pr["on"]:
            self._note(aviso["texto"])

    def gps_state(self, msg=None):
        w = getattr(self, "gps_lbl", None)
        if not w:
            return
        if msg:
            w.text = msg
            return
        if not self.me:
            w.text = "Buscando satélites… (al aire libre, lejos de techos)"
            return
        lat, lon, acc = self.me
        st = getattr(self, "_stream", None)
        txt = f"GPS [color={_acc_color(acc)}]±{acc:.1f} m[/color]"
        if not getattr(st, "precise", True):
            txt = "Ubicación solo aproximada: elija «Precisa» en los permisos de la app"
        elif getattr(st, "rough", False):
            txt = f"Posición aproximada (±{acc:.0f} m): buscando satélites, mejor al aire libre"
        away = self._away_m()
        if away > 300:
            w.markup = True
            w.text = f"{txt}  ·  está a {away / 1000:.1f} km del predio".replace(".", ",")
            return
        t = self._target(self.sel)
        p = self._ends().get(self.sel) if self.sel else None
        if t and p:
            dist = G.distance_m(lat, lon, *p)
            br = G.bearing_deg(lat, lon, *p)
            rumbo = ("norte", "noreste", "este", "sureste", "sur", "suroeste", "oeste", "noroeste")[int((br + 22.5) % 360 // 45)]
            txt += f"  ·  {t['label']}: a {_fmt_m(dist)} al {rumbo}"          # Roboto no trae flechas: salían cuadros
        w.markup = True
        w.text = txt

    # ----------------------------------------------------------- datos
    def designs(self):
        out = []
        for d in _store().all():
            if T.is_sectors(d) or not d.get("rows"):
                continue
            if in_predio(d, self.p) or d.get("gps"):
                out.append(d)
        return out

    def _target(self, key):
        return {t["key"]: t for t in G.targets(self.d)}.get(key) if key else None

    def _ends(self) -> dict:
        """Dónde están hoy los extremos de las hileras: {clave: (lat, lon)}."""
        if self.d.get("field"):
            import field_link as F
            rows = F.row_ends(self.d, self.map.rows_by_key)
            if rows:
                return {f"{i}:{e}": to_latlon(self.p["plan"], *xy)
                        for i, pair in enumerate(rows) for e, xy in zip(G.ENDS, pair)}
        return G.current_ends(self.d)

    def _off(self) -> dict:
        """Metros entre cada marca y donde el ensayo tiene hoy ese extremo."""
        ends = self._ends()
        return {k: G.distance_m(m["lat"], m["lon"], *ends[k]) for k, m in G.marks(self.d).items() if k in ends}

    def save(self):
        """Guarda en el teléfono al tiro; sube a Drive cuando se deja de guardar unos segundos (cada marca lanzaba
        una sincronización de 10 s o más, y se pisaban entre ellas)."""
        _store().save(T.normalize(self.d))
        ev = getattr(self, "_sync_ev", None)
        if ev:
            ev.cancel()
        self._sync_ev = Clock.schedule_once(lambda *_: self._sync(), 8)

    def _sync(self):
        self._sync_ev = None
        try:
            from ui.design_ui import sync_now
            sync_now()
        except Exception:  # noqa: BLE001
            pass

    # ----------------------------------------------------------- armado
    def build(self):
        body = self.clear()
        self.preds = predios()
        if not self.preds:
            k = card()
            k.add_widget(lbl("No hay predios con mapa satelital en el teléfono.", 14, True))
            body.add_widget(k)
            return
        self.p = self.preds[min(self.predio_i, len(self.preds) - 1)]
        ds = self.designs()
        if len(self.preds) > 1:
            body.add_widget(pills_row([(x["name"], lambda i=i: self.set_predio(i), x is self.p, None, GREEN)
                                       for i, x in enumerate(self.preds)], 34))
        if not ds:
            k = card()
            k.add_widget(lbl("Este predio no tiene diseños de ensayo por hileras.", 14, True))
            body.add_widget(k)
            return
        self.d = next((d for d in ds if d["uid"] == self.uid), ds[0])
        self.uid = self.d["uid"]
        body.add_widget(pills_row([(d["name"], lambda u=d["uid"]: self.set_design(u), d["uid"] == self.uid, None, BERRY)
                                   for d in ds], 34))
        from kivy.core.window import Window
        self._walk_box = MDBoxLayout(orientation="vertical", adaptive_height=True)
        body.add_widget(self._walk_box)      # el recorrido en curso va primero: «Marcar aquí» sin desplazarse
        self.map = GpsMap(self.p["plan"], self.on_pick, size_hint_y=None, height=self._map_h())
        self.map.rows_by_key = field_rows(self.p["code"])
        body.add_widget(self.map)
        self.gps_lbl = lbl("Buscando satélites…", 13.5, True, GREEN)
        body.add_widget(self.gps_lbl)
        self._zones = self._zones_prev = None
        self.zone_lbl = None
        self.panel = MDBoxLayout(orientation="vertical", adaptive_height=True, spacing=dp(8))
        body.add_widget(self.panel)
        self.refresh()
        Clock.schedule_once(lambda *_: self.show_trial(animate=False), 0)

    def _map_h(self):
        from kivy.core.window import Window
        return max(dp(190), Window.height * .27) if self.walk else max(dp(300), Window.height * .5)

    def set_predio(self, i):
        self.predio_i = i
        self.uid = ""
        self.build()

    def set_design(self, uid):
        self.uid = uid
        self.sel = ""
        self.preview = None
        self.build()

    def refresh(self):
        """Redibuja el ensayo, las marcas y la lista."""
        geo = (self.preview or {}).get("geo")
        d = dict(self.d, geo=geo, row_gap=self.preview["row_gap"], field=None) if self.preview else self.d
        self.map.trials = [(T.normalize(d), T.normalize(d)["geo"])]
        self.map.chosen = self.uid
        res = self.preview["res"] if self.preview else self._off()
        mks = []
        pl = {key: t for t in G.targets(self.d, plots=True) if t["end"] == "plot" for key in W.keys_of(t)}
        for k, m in G.marks(self.d).items():
            t = self._target(k)
            if not t and k in pl:                # límite de parcela: «I T2» (inicio) o «F T2» (fin)
                code = k.split(":p:")[1].split("|")[0]
                mks.append((m["lat"], m["lon"], ("I " if k.endswith(":a") else "F ") + code,
                            _acc_color(m.get("acc") or 9), k == self.sel))
                continue
            if not t:
                continue
            short = f"{'I' if t['end'] == 'head' else 'F'} {t['row_name'].replace('Hilera ', '')}"
            mks.append((m["lat"], m["lon"], short, _acc_color(m.get("acc") or 9), k == self.sel))
        goal = self._ends().get(self.sel) if self.sel and self.sel not in G.marks(self.d) else None
        self.map.set_gps(mks=mks, goal=goal)
        self._zones_prev = getattr(self, "_zones", None) or getattr(self, "_zones_prev", None)
        self._zones = None                   # el dibujo cambió: se vuelve a armar en la próxima lectura
        self.fill_panel(res)
        self.gps_state()

    def fill_panel(self, res):
        P = self.panel
        P.clear_widgets()
        ms = G.marks(self.d)
        if self.preview:
            r = self.preview
            k = card()
            k.add_widget(lbl("Ajuste con las marcas GPS (guardado en el ensayo)" if self.saved
                             else "Ajuste con las marcas GPS (sin guardar)", 15, True, GREEN))
            g = r["geo"]
            per_row = "rows" in r
            if per_row:
                lines = ["Cada hilera se estira o acorta entera hasta sus marcas; las parcelas conservan sus "
                         "proporciones. Las hileras sin marcar siguen a las marcadas."]
                lines += [f"{x['name']}: {T.fmt_m(x['m'])} m (diseño {T.fmt_m(x['design'])} m)"
                          + ("" if x["marked"] else " · sin marcar") for x in r["rows"][:12]]
                if len(r["rows"]) > 12:
                    lines.append(f"… y {len(r['rows']) - 12} hileras más")
            else:
                lines = [f"Calculado: {', '.join(r['solved'])}.",
                         f"Diferencia media de las marcas: ±{r['rms']:.2f} m."]
            lines.append(f"Rumbo de las hileras: {g['bearing']:.1f}°")
            if "largo real" in r["solved"]:
                lines.append(f"Largo real: {g.get('k', 1) * 100:.1f} % del diseño")
            if "distancia entre hileras" in r["solved"]:
                lines.append(f"Distancia entre hileras: {r['row_gap']:.2f} m")
            k.add_widget(lbl("\n".join(lines), 13, False, theme.MUTED))
            for text in fit_warnings(r):
                k.add_widget(lbl(text, 13, True, "#C0392B"))
            for text in self._plot_lines(r):
                k.add_widget(lbl(text, 12.5, False, theme.MUTED))
            for w in r.get("marks_warn") or []:
                k.add_widget(lbl(w["text"], 12.5, True, "#C0392B"))
            if any(":p:" in key for key in ms):
                full = G.is_full(self.d)
                k.add_widget(lbl("Marcas de parcela:", 12.5, True, theme.INK))
                k.add_widget(pills_row([("Según su precisión", lambda: self.set_full(False), not full, None, GREEN),
                                        ("Tal cual", lambda: self.set_full(True), full, None, GREEN)], 34))
            if self._ends() or len({key.split(":")[1] for key in ms}) == 2:
                k.add_widget(pills_row([("Cada hilera a sus marcas", lambda: self.set_mode("rows"), per_row, None, GREEN),
                                        ("Todo parejo", lambda: self.set_mode("whole"), not per_row, None, GREEN)], 34))
            if self.saved:
                k.add_widget(buttons([("Volver a como estaba", self.undo_fit, "g")], 44) if can_restore(self.d)
                             else lbl("Queda guardado: al abrir la app el ensayo sigue así.", 12.5, False, theme.MUTED))
            else:
                k.add_widget(buttons([("Guardar ubicación", self.save_fit, "d"), ("Cancelar", self.cancel_fit, "g")], 44))
            P.add_widget(k)
        wc = self._walk_card()
        self._walk_box.clear_widgets()
        if wc is not None and self.walk:
            self._walk_box.add_widget(wc)
        elif wc is not None:
            P.add_widget(wc)
        self.map.height = self._map_h()
        k = card()
        n = sum(1 for key in ms if self._target(key))
        k.add_widget(lbl(f"Marcas: {n} de {len(G.targets(self.d))}", 15, True, GREEN))
        k.add_widget(lbl("Párese en el punto, toque «Marcar» y quédese quieto ~30 s: se promedian las "
                         "lecturas. Con el inicio y el fin de la primera y la última hilera basta: las del "
                         "medio las siguen. Si una hilera es más corta o más larga, márquela también.",
                         12.5, False, theme.MUTED))
        if ms:
            k.add_widget(buttons([("Ajustar el ensayo a las marcas", self.do_fit, "p")], 46))
            if can_restore(self.d) and not self.preview:
                k.add_widget(buttons([("Volver a como estaba antes del ajuste", self.undo_fit, "g")], 42))
        P.add_widget(k)
        for t in G.targets(self.d):
            P.add_widget(self.mark_row(t, ms.get(t["key"]), res.get(t["key"])))

    def mark_row(self, t, m, r):
        sel = t["key"] == self.sel
        k = card()
        if sel:
            k.md_bg_color = c(theme.LEAF_SOFT if theme.is_dark() else "#EEF5EF")
        head = MDBoxLayout(size_hint_y=None, height=dp(24))
        head.add_widget(lbl(t["label"], 14, True, GREEN))
        k.add_widget(head)
        if m:
            sub = f"Marcada [color={_acc_color(m.get('acc') or 9)}]±{(m.get('acc') or 0):.2f} m[/color] · {m.get('n', 1)} lecturas"
            if m.get("edited"):
                sub += " · corregida a mano"
            if r is not None:
                sub += f" · se aleja {r:.2f} m del ensayo"
            w = lbl(sub, 12.5, False, theme.MUTED)
            w.markup = True
            k.add_widget(w)
            k.add_widget(buttons([("Repetir", lambda: self.start_mark(t["key"]), "g"),
                                  ("Corregir", lambda: self.nudge_dialog(t["key"]), "g"),
                                  ("Quitar", lambda: self.remove_mark(t["key"]), "g")], 40))
        else:
            k.add_widget(lbl(f"Sin marcar · a {_fmt_m(t['u'])} de la cabecera" if t["u"] else "Sin marcar · cabecera",
                             12.5, False, theme.MUTED))
            k.add_widget(buttons([("Marcar aquí", lambda: self.start_mark(t["key"]), "d"),
                                  ("Guiarme", lambda: self.select(t["key"]), "g")], 40))
        return k

    # ----------------------------------------------------------- recorrido por tratamientos
    def _plot_lines(self, r) -> list[str]:
        """Cuánto corrigió el ajuste a los límites de parcela marcados (nada si no hay)."""
        try:
            txt = W.pieces_text(r)
        except Exception as exc:  # noqa: BLE001 (es información: nunca debe romper la pantalla)
            import crashguard
            crashguard.quiet(exc, "recorrido: cuánto se corrió")
            return []
        return [txt] if txt else []

    def set_full(self, full):
        """«Usar mis marcas tal cual» (sin ponderar por precisión): se guarda en el diseño y se recalcula el ajuste."""
        if G.is_full(self.d) == full:
            return
        G.set_full(self.d, full)
        self.do_fit("rows")

    def _has_plots(self) -> bool:
        return len(G.targets(self.d, plots=True)) > len(G.targets(self.d))

    def _walk_card(self):
        if not self._has_plots():
            return None
        ms = G.marks(self.d)
        k = card()
        k.add_widget(lbl("Recorrido por tratamientos", 15, True, GREEN))
        w = self.walk
        if not w:
            done = sum(W.progress(self.d, i, ms)[0] for i in range(len(self.d.get("rows") or [])))
            k.add_widget(lbl("Camine (o vaya en la máquina) por una hilera y toque «Marcar aquí» al pasar el inicio y el "
                             "fin de cada parcela. El teléfono le va diciendo cuál sigue y vibra cuando está cerca. "
                             "Después el ensayo se ajusta a esas marcas, parcela por parcela."
                             + (f"\nLímites de parcela marcados: {sum(1 for key in ms if ':p:' in key)}." if done else ""),
                             12.5, False, theme.MUTED))
            k.add_widget(buttons([("Empezar recorrido", self.walk_start, "d")], 44))
            return k
        row = w["row"]
        ts = W.row_targets(self.d, row)
        nm = ts[0]["row_name"] if ts else f"Hilera {row + 1}"
        a, b = W.progress(self.d, row, ms)
        k.add_widget(lbl(f"{nm} · {a} de {b} marcados", 14, True, theme.INK))
        nxt = W.next_target(self.d, row, ms, w["skip"])
        if nxt:
            big = lbl("Sigue: " + W.label(nxt), 16, True, GREEN)
            k.add_widget(big)
            guide = MDBoxLayout(size_hint_y=None, height=dp(34), spacing=dp(8))
            self.walk_arrow = Arrow(size_hint=(None, None), size=(dp(30), dp(30)), pos_hint={"center_y": .5},
                                    theme_text_color="Custom", text_color=c(GREEN), font_size=dp(28))
            guide.add_widget(self.walk_arrow)
            self.walk_lbl = lbl("", 13.5, False, theme.INK)
            self.walk_lbl.markup = True
            guide.add_widget(self.walk_lbl)
            k.add_widget(guide)
            self._walk_fix()
            k.add_widget(buttons([("Marcar aquí", self.walk_mark, "d"), ("Saltar", self.walk_skip, "g")], 52))
        else:
            self.walk_lbl = None
            self.walk_arrow = None
            k.add_widget(lbl("Hilera completa. Pase a la siguiente o termine para ajustar el ensayo.", 13, False, theme.MUTED))
        z = getattr(self, "_zones", None) or getattr(self, "_zones_prev", None)      # nunca vacía: una etiqueta sin texto deja un hueco hasta la próxima lectura
        donde = ("Estás en: [b]" + z.nombre(z.actual) + "[/b]") if z and not z.sin_dato else "Buscando en qué parcela estás…"
        self.walk_zone = lbl(donde + (f"\n{self._walk_msg}" if self._walk_msg else ""), 12.5, False, theme.MUTED)
        self.walk_zone.markup = True
        k.add_widget(self.walk_zone)
        k.add_widget(pills_row([("Hilera anterior", lambda: self.walk_row(-1), False, 140, GREEN),
                                ("Hilera siguiente", lambda: self.walk_row(1), False, 150, GREEN)], 34))
        k.add_widget(buttons([("Deshacer", self.walk_undo, "g"), ("Terminar y ajustar", self.walk_finish, "p")], 44))
        return k

    def walk_start(self):
        ms = G.marks(self.d)
        self.walk = {"row": W.first_row_pending(self.d, ms), "skip": set(), "hist": []}
        self._walk_msg = ""
        self._near = ""
        self.refresh()

    def walk_row(self, step):
        n = len(self.d.get("rows") or [])
        if not self.walk or not n:
            return
        self.walk["row"] = (self.walk["row"] + step) % n
        self.walk["skip"] = set()
        self._near = ""
        self.refresh()

    def _walk_geo(self):
        return self.map.trials[0][1] if getattr(self.map, "trials", None) else None

    def _walk_fix(self):
        """Con cada lectura: a cuántos metros y hacia dónde queda el límite que sigue; vibra una vez al acercarse."""
        w = getattr(self, "walk", None)
        lbl_w = getattr(self, "walk_lbl", None)
        if not w or lbl_w is None or not getattr(self, "map", None):
            return
        nxt = W.next_target(self.d, w["row"], G.marks(self.d), w["skip"])
        if not nxt:
            return
        pt = W.predicted(self._walk_geo(), nxt)
        arrow = getattr(self, "walk_arrow", None)
        if arrow is not None:
            arrow.opacity = 0
        if not self.me or getattr(self._stream, "rough", False):
            lbl_w.text = "Esperando una lectura buena del GPS…"
            return
        if not pt:
            lbl_w.text = "Marque cuando pase por ahí (ubique antes el ensayo en el mapa para que le indique hacia dónde)."
            return
        m, br = W.guide(self.me, pt)
        if arrow is not None and m > W.NEAR_M:
            arrow.bearing = br                 # el mapa tiene el norte arriba
            arrow.opacity = 1
        lbl_w.text = (f"a {_fmt_m(m)} al {W.rumbo(br)} · ±{self.me[2]:.0f} m" if m > W.NEAR_M
                      else f"[b]Ya casi: está a {_fmt_m(m)}[/b] · marque al pasar el punto")
        if m <= W.NEAR_M and self._near != nxt["key"]:
            self._near = nxt["key"]
            pr = Z.prefs()
            if pr["on"]:
                self._alerts.fire("cerca", pr["sound"], pr["vibrate"])

    def walk_mark(self):
        w = self.walk
        nxt = W.next_target(self.d, w["row"], G.marks(self.d), w["skip"]) if w else None
        if not nxt:
            return
        tap = time.time()
        if not W.mark_from(self.d, nxt["key"], self.recent, tap):
            self._note("Aún no hay lecturas del GPS: espere un momento y vuelva a tocar")
            return
        w["hist"].append(nxt)
        w["row"] = W.advance_row(self.d, w["row"], G.marks(self.d), w["skip"])
        self.preview = None
        self.save()
        key = nxt["key"]
        # las lecturas que llegan en los segundos siguientes completan la marca (ubicarla en el instante del toque)
        self._pending[key] = Clock.schedule_once(lambda *_: self._walk_after(key), W.DESPUES_S + .6)
        pr = Z.prefs()
        if pr["on"]:
            self._alerts.fire("marca", pr["sound"], pr["vibrate"])
        self.refresh()

    def _note(self, text):
        """Un aviso: en el recorrido va en la propia tarjeta (el aviso flotante taparía los botones); fuera, flotante."""
        if self.walk and getattr(self, "walk_zone", None) is not None:
            self._walk_msg = text
            z = self._zones
            donde = ("Estás en: [b]" + z.nombre(z.actual) + "[/b]") if z and not z.sin_dato else ""
            self.walk_zone.text = (donde + "\n" if donde else "") + text
        else:
            app().toast(text)

    def _walk_after(self, key):
        """Ubica la marca en el instante del toque con las lecturas de antes y de después."""
        ev = self._pending.pop(key, None)
        if ev:
            ev.cancel()
        res = W.finish_mark(self.d, key, self.recent)
        if res:
            self.save()
        if res == "quieta":
            self._note("Pocas lecturas para ubicar la marca en movimiento: quedó el promedio. Si necesita precisión, marque quieto.")

    def _walk_flush(self):
        """Al terminar o salir: las marcas que esperaban lecturas se calculan con lo que haya."""
        for key in list(self._pending):
            self._walk_after(key)

    def walk_skip(self):
        w = self.walk
        nxt = W.next_target(self.d, w["row"], G.marks(self.d), w["skip"]) if w else None
        if nxt:
            w["skip"].add(nxt["key"])
            self.refresh()

    def walk_undo(self):
        w = self.walk
        if not w or not w["hist"]:
            self._note("No hay nada que deshacer")
            return
        t = w["hist"].pop()
        W.remove_mark(self.d, t)
        w["row"] = t["row"]
        w["skip"].discard(t["key"])
        self._near = ""
        self.preview = None
        self.save()
        self.refresh()

    def walk_finish(self):
        self._walk_flush()
        self.walk = None
        self.walk_lbl = None
        if G.marks(self.d):
            self.do_fit("rows")
        else:
            self.refresh()

    # ----------------------------------------------------------- mapa
    def on_pick(self, uid, sh):
        pass

    def select(self, key):
        self.sel = key
        self.refresh()
        p = G.predicted(self.d, key)
        if p:
            self.map.focus_box(*self._box([p] + ([self.me[:2]] if self.me else []), 15), fill=.7)

    def _box(self, pts, pad):
        xy = [to_plan(self.p["plan"], la, lo) for la, lo in pts]
        xs, ys = [p[0] for p in xy], [p[1] for p in xy]
        return min(xs) - pad, min(ys) - pad, max(xs) + pad, max(ys) + pad

    def center_me(self):
        if not self.me:
            app().toast("Aún no hay señal GPS")
            return
        if self._away_m() > 300:
            app().toast(f"Está a {self._away_m() / 1000:.1f} km de este predio".replace(".", ","))
            return
        self.map.focus_box(*self._box([self.me[:2]], 25), fill=.8)

    def show_trial(self, animate=True):
        b = self.map.bounds_of(self.uid)
        pts = [(m["lat"], m["lon"]) for m in G.marks(self.d).values()]
        if b:
            pad = 12
            box = (b[0] - pad, b[1] - pad, b[2] + pad, b[3] + pad)
            if pts:
                bx = self._box(pts, pad)
                box = (min(box[0], bx[0]), min(box[1], bx[1]), max(box[2], bx[2]), max(box[3], bx[3]))
            self.map.focus_box(*box, fill=.85, animate=animate)
        elif pts:
            self.map.focus_box(*self._box(pts, 20), fill=.85, animate=animate)
        elif self.me:
            self.center_me()

    # ----------------------------------------------------------- marcar
    def start_mark(self, key):
        from kivymd.uix.dialog import MDDialog
        from kivymd.uix.button import MDFlatButton, MDRaisedButton
        self.sel = key
        self.marking = key
        self.fixes = []
        self._t0 = time.time()
        t = self._target(key)
        box = MDBoxLayout(orientation="vertical", adaptive_height=True, spacing=dp(6))
        self.mk_main = lbl("Esperando lecturas…", 20, True, GREEN, halign="center")
        self.mk_sub = lbl("Quédese quieto sobre el punto, con el teléfono a la altura del pecho.", 12.5, False,
                          theme.MUTED, halign="center")
        self.mk_bar = MDBoxLayout(size_hint_y=None, height=dp(8))
        box.add_widget(self.mk_main)
        box.add_widget(self.mk_sub)
        box.add_widget(self.mk_bar)
        self.mk_ok = MDRaisedButton(text="GUARDAR MARCA", disabled=True, md_bg_color=c(theme.fill(GREEN)),
                                    theme_text_color="Custom", text_color=c(theme.on(theme.fill(GREEN))),
                                    on_release=lambda *_: self.finish_mark())
        from ui.common import dialog_bg
        self.mk_dialog = MDDialog(title=f"Marcando: {t['label']}", type="custom", content_cls=box,
                                  auto_dismiss=False, md_bg_color=dialog_bg(),
                                  buttons=[MDFlatButton(text="CANCELAR", on_release=lambda *_: self.cancel_mark()),
                                           self.mk_ok])
        self.mk_dialog.open()
        self._mk_ev = Clock.schedule_interval(lambda *_: self._mark_tick(), .5)
        self.refresh()

    def _mark_tick(self):
        if not self.marking:
            return False
        secs = time.time() - self._t0
        a = G.average(self.fixes)
        if not a:
            self.mk_main.text = f"Esperando lecturas… {secs:.0f} s"
            return True
        self.mk_main.markup = True
        self.mk_main.text = f"[color={_acc_color(a['acc'])}]±{a['acc']:.2f} m[/color]"
        extra = f" · {a['dropped']} descartada(s)" if a["dropped"] else ""
        self.mk_sub.text = (f"{a['n']} lecturas en {secs:.0f} s{extra} · dispersión {a['spread']:.1f} m\n"
                            + ("Listo: puede guardar (esperar más afina el promedio)." if secs >= MARK_SECS else
                               f"Siga quieto… quedan {MARK_SECS - secs:.0f} s"))
        self.mk_ok.disabled = a["n"] < 5
        bar = self.mk_bar
        bar.canvas.clear()
        with bar.canvas:
            Color(*c(theme.LEAF_SOFT if theme.is_dark() else "#E3E9E2"))
            from kivy.graphics import RoundedRectangle
            RoundedRectangle(pos=bar.pos, size=bar.size, radius=[dp(4)])
            Color(*c(_acc_color(a["acc"])))
            RoundedRectangle(pos=bar.pos, size=(bar.width * min(1, secs / MARK_SECS), bar.height), radius=[dp(4)])
        return True

    def finish_mark(self):
        a = G.average(self.fixes)
        key = self.marking
        self._end_mark()
        if not a:
            return
        G.set_mark(self.d, key, a)
        self.save()
        app().toast(f"Marca guardada · ±{a['acc']:.2f} m")
        self.preview = None
        if self._ends() or len(G.marks(self.d)) > 1:
            self.do_fit()                     # muestra al tiro cómo queda; se guarda o se cancela
        else:
            self.refresh()

    def cancel_mark(self):
        self._end_mark()
        self.refresh()

    def _end_mark(self):
        self.marking = None
        ev = getattr(self, "_mk_ev", None)
        if ev:
            ev.cancel()
        if getattr(self, "mk_dialog", None):
            self.mk_dialog.dismiss()
            self.mk_dialog = None

    def remove_mark(self, key):
        from ui.common import confirm
        t = self._target(key)

        def go():
            G.set_mark(self.d, key, None)
            self.save()
            self.preview = None
            self.refresh()
            self._refit_if_applied()
        confirm("Quitar marca", f"¿Quitar la marca «{t['label']}»?", [("CANCELAR", None), ("QUITAR", go)])

    def nudge_dialog(self, key):
        """Corrección fina a mano: correr la marca de a 10 o 50 cm (N/S/E/O)."""
        from kivymd.uix.dialog import MDDialog
        from kivymd.uix.button import MDFlatButton
        t = self._target(key)
        self.sel = key
        state = {"de": 0.0, "dn": 0.0}
        info = lbl("Sin cambios", 14, True, GREEN, halign="center")
        box = MDBoxLayout(orientation="vertical", adaptive_height=True, spacing=dp(6))
        box.add_widget(lbl("Corra la marca hasta donde corresponde (se ve en el mapa).", 12.5, False,
                           theme.MUTED, halign="center"))
        box.add_widget(info)

        def mv(de, dn):
            state["de"] += de
            state["dn"] += dn
            G.nudge(self.d, key, de, dn)
            parts = []
            if abs(state["dn"]) > 1e-6:
                parts.append(f"{abs(state['dn']):.1f} m al {'norte' if state['dn'] > 0 else 'sur'}")
            if abs(state["de"]) > 1e-6:
                parts.append(f"{abs(state['de']):.1f} m al {'este' if state['de'] > 0 else 'oeste'}")
            info.text = " · ".join(parts) or "Sin cambios"
            self.preview = None
            self.refresh()

        for step in (.1, .5):
            box.add_widget(buttons([(f"N {step:g}", lambda s=step: mv(0, s), "g"),
                                    (f"S {step:g}", lambda s=step: mv(0, -s), "g"),
                                    (f"E {step:g}", lambda s=step: mv(s, 0), "g"),
                                    (f"O {step:g}", lambda s=step: mv(-s, 0), "g")], 40))

        def done(save):
            if save:
                self.save()
            else:
                G.nudge(self.d, key, -state["de"], -state["dn"])
                if not (state["de"] or state["dn"]):
                    pass
            dlg.dismiss()
            self.refresh()
            if save:
                self._refit_if_applied()
        from ui.common import dialog_bg
        dlg = MDDialog(title=f"Corregir: {t['label']}", type="custom", content_cls=box, auto_dismiss=False,
                       md_bg_color=dialog_bg(),
                       buttons=[MDFlatButton(text="DESHACER", on_release=lambda *_: done(False)),
                                MDFlatButton(text="LISTO", on_release=lambda *_: done(True))])
        dlg.open()

    # ----------------------------------------------------------- ajuste
    def set_mode(self, mode):
        self.do_fit(mode)

    def do_fit(self, mode=""):
        ends = self._ends()
        r = compute_fit(self.d, ends, mode)
        if not r:
            app().toast("Marque al menos un punto")
            return
        if len(G.marks(self.d)) == 1 and not ends:
            app().toast("Con 1 marca solo se mueve: ubique antes el ensayo en el mapa o marque otro punto")
        self.preview = r
        self.saved = False
        if r.get("al_reves"):
            perf.note("gps.ajuste", "NO guardado: la Hilera 1 quedaría al este · " + estado(self.d))
            app().toast("Revise las marcas: la Hilera 1 quedaría al este. El ajuste no se guardó")
        else:
            self._auto_save(r)
        self.refresh()
        Clock.schedule_once(lambda *_: self.show_trial(), 0)

    def _auto_save(self, r):
        """El ajuste con las marcas se guarda solo: si no, al volver a abrir la app el ensayo quedaba como antes.
        Se recuerda cómo estaba para poder volver («Volver a como estaba»)."""
        self._remember()
        G.apply(self.d, r)
        self.d.get("gps", {}).pop("fit_off", None)
        self.save()
        self.saved = True
        perf.note("gps.ajuste", "guardado · " + estado(self.d))

    def _remember(self):
        # una vez por visita: probar «Tal cual» o «Todo parejo» no debe tapar cómo estaba al principio
        if self._remembered != self.uid or not can_restore(self.d):
            remember(self.d)
            self._remembered = self.uid

    def undo_fit(self):
        """Deja el ensayo como estaba antes de ajustarlo con las marcas (las marcas siguen guardadas)."""
        if not restore(self.d):
            return
        self._remembered = ""
        self.preview = None
        self.saved = False
        self.save()
        app().toast("Ensayo como estaba antes del ajuste")
        self.refresh()

    def _refit_if_applied(self):
        """Cambió una marca de un ensayo ya ajustado (corregida o quitada): el ajuste la sigue."""
        if (self.d.get("gps") or {}).get("fit") and G.marks(self.d):
            self.preview = None
            self.do_fit()

    def save_fit(self):
        self._remember()
        G.apply(self.d, self.preview)
        self.d.get("gps", {}).pop("fit_off", None)
        self.preview = None
        self.saved = True
        self.save()
        app().toast("Ensayo ubicado con GPS")
        self.refresh()

    def cancel_fit(self):
        self.preview = None
        self.refresh()


def open_gps_fit(uid: str = ""):
    _screen(GpsFitScreen, "gps_ajuste")
    scr = app().sm.get_screen("gps_ajuste")
    if uid:
        scr.uid = uid
    app().go("gps_ajuste")
