"""
ui/calc_ui.py
=============
Calculadora de rendimiento (Rendimiento › Calculadora): cuánta fruta hay por planta o por
superficie a partir de una pesada, descontando el envase, o de frutos contados.

Las cuentas y los mensajes salen de calculadora.py; la «Tara de envases y bandejas» y el
«Historial de consultas», de calculadora_db.py. Aquí solo está la pantalla. Todo queda únicamente
en este equipo (la unidad y las últimas plantas/ha, en platform_utils.global_set): no va a Drive ni
a la sincronización. Si no se puede guardar, la calculadora sigue funcionando.
"""
from __future__ import annotations

import sqlite3

from kivy.factory import Factory
from kivy.lang import Builder
from kivy.metrics import dp
from kivy.properties import NumericProperty, ObjectProperty, StringProperty
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.screen import MDScreen

import calculadora as C
import calculadora_db as D
from platform_utils import IS_ANDROID, global_get, global_set
from ui import theme
from ui.plantas_ui import PlRow, _screen, app, buttons, card, lbl, pills_row, section
from ui.theme import c

ACCENT = "#2F7F92"
GREEN = "#1F3B2D"
ULTIMAS = 3               # consultas a la vista en la calculadora; el resto, en su pantalla
MARCO = ("entre_hileras", "entre_plantas")

KV = """
#:import c ui.theme.c
#:import theme ui.theme
<CalcScreen>:
    md_bg_color: 0, 0, 0, 0
    MDBoxLayout:
        orientation: "vertical"
        TopBar:
            title: root.title
            left_action_items: [["arrow-left", lambda x: app.back()]]
        ScrollView:
            id: scroll
            do_scroll_x: False
            MDBoxLayout:
                id: body
                orientation: "vertical"
                adaptive_height: True
                padding: dp(14), dp(10), dp(14), dp(20)
                spacing: dp(10)
        MDBoxLayout:
            id: result
            orientation: "vertical"
            adaptive_height: True
            padding: dp(16), dp(10), dp(16), dp(12)
            spacing: dp(4)
            canvas.before:
                Color:
                    rgba: c(theme.panel(), .97)
                RoundedRectangle:
                    pos: self.pos
                    size: self.size
                    radius: [dp(22), dp(22), 0, 0]
                Color:
                    rgba: c("#2F7F92", .45)
                Line:
                    points: [self.x + dp(20), self.top, self.right - dp(20), self.top]
                    width: dp(1)

<HistScreen>:
    md_bg_color: 0, 0, 0, 0
    MDBoxLayout:
        orientation: "vertical"
        TopBar:
            title: "Historial de consultas"
            left_action_items: [["arrow-left", lambda x: app.back()]]
            right_action_items: [["content-copy", lambda x: root.copiar_todo(), "Copiar todos"]]
        MDBoxLayout:
            id: nota
            adaptive_height: True
            padding: dp(16), dp(10), dp(16), dp(6)
        RecycleView:
            id: rv
            viewclass: "HistRow"
            do_scroll_x: False
            bar_width: dp(4)
            RecycleBoxLayout:
                orientation: "vertical"
                default_size: None, dp(66)
                default_size_hint: 1, None
                size_hint_y: None
                height: self.minimum_height
                padding: dp(14), dp(4), dp(14), dp(20)
                spacing: dp(6)

<HistRow>:
    canvas.before:
        Color:
            rgba: c(theme.panel(), .9)
        RoundedRectangle:
            pos: self.pos
            size: self.size
            radius: [dp(14)]
"""


# ====================================================================== lo guardado en el equipo
def _sql(fn, default=None, aviso: str = ""):
    """fn() con la base; si falla (disco lleno, archivo ocupado…) avisa y la pantalla sigue."""
    try:
        return fn()
    except sqlite3.Error as exc:
        import crashguard
        crashguard.quiet(exc, "calculadora: base interna")
        if aviso:
            app().toast(aviso)
        return default


def envases() -> list[dict]:
    """[{id, nombre, tara}], con «Sin envase» primero."""
    return _sql(lambda: D.open_db().envases(), None) or [{"id": None, **D.SIN_ENVASE}]


def historial() -> list[dict]:
    return _sql(lambda: D.open_db().historial(), None) or []


def solo_aqui() -> str:
    return f"Queda solo en este {'teléfono' if IS_ANDROID else 'equipo'} y no entra en las copias de seguridad."


def fila(x: dict) -> dict:
    """Una consulta como fila del historial, con los resultados de cuando se guardó."""
    d, r = x["datos"], x["resultados"]
    por = f"{C.formato(r.get('g_planta'))} g/planta" if d.get("modo") == "planta" else f"{C.formato(r.get('g_m2'))} g/m²"
    return {"cid": x["id"], "title": _plano(d.get("nombre") or "Cálculo"),
            "subtitle": f"{D.fecha_texto(x['fecha'])} · {por}", "swatch": c(ACCENT), "value_w": 116,
            "value": f"{C.formato(r['kg_ha'])} kg/ha" if r.get("kg_ha") is not None else "—"}


def _plano(s: str) -> str:
    """Texto escrito por la persona, sin que «[» se lea como formato."""
    from kivy.utils import escape_markup
    return escape_markup(str(s))


def lecturas(text: str) -> tuple[str, str] | None:
    """(«1845», «1,845») si el número se puede leer de dos formas; None si está claro.

    El teclado numérico del teléfono no siempre tiene coma y la app recibe un punto: en vez de
    adivinar, la pantalla ofrece las dos lecturas para tocar una."""
    try:
        C.numero(text)
        return None
    except C.DatoInvalido:
        pass
    s = "".join(str(text).split())
    if s.count(".") != 1:
        return None
    out = s.replace(".", ""), s.replace(".", ",")
    try:
        for x in out:
            C.numero(x)
    except C.DatoInvalido:
        return None
    return out


# ====================================================================== piezas
class NumField(Factory.Field):
    """Campo numérico: en el PC la coma vale como decimal (el filtro de Kivy la borraba y
    «8,63» quedaba en 863)."""

    def insert_text(self, substring, from_undo=False):
        return super().insert_text(substring.replace(",", "."), from_undo=from_undo)


def _campo(cls, hint, text="", **kw):
    return cls(hint_text=hint, text=str(text or ""), multiline=False, size_hint_y=None, height=dp(56),
               write_tab=False, **kw)


def _copiar(text: str, aviso: str) -> None:
    import clip
    try:
        clip.copy(text)
        app().toast(aviso)
    except Exception as exc:  # noqa: BLE001
        app().toast(f"No se pudo copiar: {exc}")


# ====================================================================== pantalla
class CalcScreen(MDScreen):
    title = StringProperty("Calculadora")

    def __init__(self, **kw):
        super().__init__(**kw)
        self.modo = "planta"
        self.unidad = global_get("calc_unidad") if global_get("calc_unidad") in C.UNIDADES else "kg"
        self.contar = False                  # frutos contados en vez de peso
        self.envase = envases()[0]
        self.anterior = None                 # envase de una consulta reusada que hoy tiene otra tara
        self.nombre = ""
        ult = global_get("calc_plantas_ha")
        ult = ult if isinstance(ult, dict) else {}
        self.por_marco = bool(ult.get("marco"))
        self.v = {"envases": "1", **{k: str(ult.get(k) or "") for k in ("plantas_ha", *MARCO)}}

    def on_pre_enter(self, *_):
        self.build()

    # ------------------------------------------------------------ el cálculo en pantalla
    def visibles(self) -> list[str]:
        """Los campos a la vista: solo esos cuentan (lo escrito en los ocultos se conserva)."""
        out = ["frutos", "peso_fruto"] if self.contar else ["bruto"]
        if not self.contar and self.envase["tara"]:
            out.append("envases")
        if self.modo == "superficie":
            return out + ["largo", "ancho"]
        return out + ["plantas", *(MARCO if self.por_marco else ("plantas_ha",))]

    def calculo(self) -> dict:
        d = {"modo": self.modo, **{k: self.v.get(k, "").strip() for k in self.visibles()}}
        if not self.contar:
            d.update(unidad=self.unidad, envase={k: self.envase[k] for k in ("nombre", "tara")})
        return d

    # ------------------------------------------------------------ armado
    def num(self, key, hint, box, entero=False):
        f = _campo(NumField, hint, self.v.get(key, ""), input_filter="int" if entero else "float")
        # Por el texto y no por el foco: con el cuadro nativo de Android el campo no lo pierde.
        f.bind(text=lambda _w, t, k=key: self.escrito(k, t))
        self.campos[key] = f
        box.add_widget(f)

    def escrito(self, key, text):
        self.v[key] = text
        self.resultado()

    def poner(self, **kw):
        """Cambia una opción (modo, unidad, envase…) y rehace el formulario."""
        for k, val in kw.items():
            setattr(self, k, val)
        self.build()

    def build(self):
        body = self.ids.body
        body.clear_widgets()
        self.campos = {}
        aviso = _sql(lambda: D.open_db().aviso, "No se pudo abrir lo guardado en la calculadora.")
        if aviso:
            k = card()
            k.add_widget(lbl(aviso, 13, True, "#B4530A"))
            body.add_widget(k)
        body.add_widget(pills_row([(t, lambda m=m: self.poner(modo=m), m == self.modo, 150, GREEN)
                                   for m, t in C.MODOS.items()], 42))
        k = card()
        k.add_widget(section("Fruta"))
        if self.contar:
            self.num("frutos", "Frutos contados", k, entero=True)
            self.num("peso_fruto", "Peso por fruto (g)", k)
            k.add_widget(buttons([("Mejor usar un peso", lambda: self.poner(contar=False), "g")], 42))
        else:
            self.num("bruto", f"Peso ({self.unidad})", k)
            k.add_widget(pills_row([(u, lambda u=u: self.unidad_a(u), u == self.unidad, 64, ACCENT)
                                    for u in C.UNIDADES], 36))
            e = self.envase
            b = Factory.GhostButton(icon="basket-outline", text=f"Envase: {e['nombre']}" + (
                f" · {C.formato(e['tara'], 2)} g" if e["tara"] else "") + (", del historial" if e is self.anterior else ""))
            b.bind(on_release=lambda *_: self.elegir_envase())
            k.add_widget(b)
            if "envases" in self.visibles():
                self.num("envases", "Cantidad de envases", k, entero=True)
            k.add_widget(buttons([("No pesé: contar frutos", lambda: self.poner(contar=True), "g")], 42))
        body.add_widget(k)

        k = card()
        if self.modo == "planta":
            k.add_widget(section("Plantas"))
            self.num("plantas", "Número de plantas", k, entero=True)
            if self.por_marco:
                self.num("entre_hileras", "Metros entre hileras", k)
                self.num("entre_plantas", "Metros entre plantas", k)
                k.add_widget(buttons([("Escribir las plantas por hectárea", lambda: self.poner(por_marco=False), "g")], 42))
            else:
                self.num("plantas_ha", "Plantas por hectárea", k)
                k.add_widget(buttons([("Calcularlas con las distancias", lambda: self.poner(por_marco=True), "g")], 42))
        else:
            k.add_widget(section("Superficie"))
            self.num("largo", "Largo recogido (m)", k)
            self.num("ancho", "Ancho entre hileras (m)", k)
        body.add_widget(k)
        body.add_widget(buttons([("Guardar cálculo", self.guardar, "d")], 48))
        self.lista = MDBoxLayout(orientation="vertical", adaptive_height=True)
        body.add_widget(self.lista)
        self.ver_lista()
        self.resultado()

    def unidad_a(self, u):
        global_set("calc_unidad", u)
        self.poner(unidad=u)

    # ------------------------------------------------------------ resultado (siempre a la vista)
    def resultado(self):
        box = self.ids.result
        box.clear_widgets()
        r = C.calcular(self.calculo())
        if r["ok"]:
            planta = self.modo == "planta"
            line = MDBoxLayout(adaptive_height=True, spacing=dp(6))
            for t, val in (("g/planta" if planta else "g/m²", C.formato(r["g_planta" if planta else "g_m2"])),
                           ("kg/ha", C.formato(r["kg_ha"])), ("t/ha", C.formato(r["t_ha"], 2))):
                col = MDBoxLayout(orientation="vertical", adaptive_height=True)
                col.add_widget(lbl(val, 22, True, ACCENT, "center"))
                col.add_widget(lbl(t, 12, False, theme.MUTED, "center"))
                line.add_widget(col)
            box.add_widget(line)
            neto = f"Peso neto: {C.formato(r['neto_g'])} g"
            if r["descuento_g"]:
                neto += f"  (menos {C.formato(r['descuento_g'])} g de envase)"
            if planta and self.por_marco and r["plantas_ha"]:
                neto += f"  ·  {C.formato(r['plantas_ha'])} plantas/ha"
            box.add_widget(lbl(neto, 13, False, theme.INK, "center"))
            if planta and r["plantas_ha"]:
                self.recordar()
        if r["mensaje"]:
            box.add_widget(lbl(r["mensaje"], 13.5, not r["ok"], theme.MUTED if r["ok"] else theme.INK, "center"))
        for key in self.visibles():
            dos = lecturas(self.v.get(key, ""))
            if dos and key in self.campos:
                f = self.campos[key]
                box.add_widget(lbl(f"{f.hint_text}: ¿cuál es?", 12.5, False, theme.MUTED, "center"))
                box.add_widget(buttons([(x, lambda x=x, f=f: setattr(f, "text", x), "g") for x in dos], 42))
                break

    def recordar(self):
        d = {"marco": self.por_marco, **{k: self.v.get(k, "") for k in ("plantas_ha", *MARCO)}}
        if d != global_get("calc_plantas_ha"):
            global_set("calc_plantas_ha", d)

    # ------------------------------------------------------------ historial de consultas
    def ver_lista(self):
        self.lista.clear_widgets()
        h = historial()
        k = card()
        k.add_widget(section("Historial de consultas" + (f" · {len(h)}" if h else "")))
        for x in h[:ULTIMAS]:
            row = PlRow(**{a: v for a, v in fila(x).items() if a != "cid"})
            row.bind(on_release=lambda *_, i=x["id"]: opciones(i))
            k.add_widget(row)
        if h:
            k.add_widget(buttons([("Copiar todos", copiar_todo, "g")]
                                 + ([("Ver todas", open_hist, "g")] if len(h) > ULTIMAS else []), 42))
        else:
            k.add_widget(lbl("Sin consultas guardadas todavía.", 13, False, theme.MUTED))
        k.add_widget(lbl(solo_aqui(), 12, False, theme.MUTED))
        self.lista.add_widget(k)

    def guardar(self):
        from ui.common import form_dialog
        d = self.calculo()
        r = C.calcular(d)
        if not r["ok"]:
            app().toast(r["mensaje"])
            return
        box = MDBoxLayout(orientation="vertical", adaptive_height=True)
        f = _campo(Factory.Field, "Nombre (opcional)", self.nombre)
        box.add_widget(f)

        def ok(_):
            try:
                D.open_db().guardar({"nombre": " ".join(f.text.split()), **d})
            except C.DatoInvalido as exc:
                app().toast(str(exc))
                return False
            except sqlite3.Error as exc:
                import crashguard
                crashguard.quiet(exc, "calculadora: guardar")
                app().toast("No se pudo guardar: el resultado sigue en pantalla.")
                return None
            self.nombre = ""
            for key in ("bruto", "frutos", "plantas"):      # lo que cambia en cada pesada (= web)
                self.v[key] = ""
            self.build()
            app().toast("Guardado en el historial")
            return None
        form_dialog("Guardar cálculo", box, ok)

    def cargar(self, d):
        """«Usar de nuevo»: los datos de una consulta en la calculadora (la guardada no cambia)."""
        self.v.update({k: str(d.get(k) or "") for k in (
            "bruto", "envases", "frutos", "peso_fruto", "plantas", "plantas_ha", *MARCO, "largo", "ancho") if k in d})
        self.nombre = d.get("nombre") or ""
        self.modo = d["modo"] if d.get("modo") in C.MODOS else "planta"
        self.contar = C.vacio(d.get("bruto"))
        if d.get("unidad") in C.UNIDADES:
            self.unidad = d["unidad"]
        if self.modo == "planta":
            self.por_marco = C.vacio(d.get("plantas_ha")) and any(not C.vacio(d.get(k)) for k in MARCO)
        if not self.contar:
            e, lista = d.get("envase"), envases()
            igual = next((x for x in lista if e and (x["nombre"], x["tara"]) == (e["nombre"], e["tara"])), None)
            # con la tara de entonces, para que dé lo mismo; la actual se puede elegir en el botón
            self.anterior = None if igual or not e else {"id": None, **e}
            self.envase = igual or self.anterior or lista[0]
        self.build()
        self.ids.scroll.scroll_y = 1

    # ------------------------------------------------------------ tara de envases y bandejas
    def elegir_envase(self):
        from ui.common import pick_dialog
        items = [(e["nombre"], f"{C.formato(e['tara'], 2)} g" if e["tara"] else "Sin descuento",
                  lambda e=e: self.poner(envase=e)) for e in envases()]
        if self.anterior:
            e = self.anterior
            items.insert(1, (e["nombre"], f"{C.formato(e['tara'], 2)} g, del historial", lambda: self.poner(envase=e)))
        pick_dialog("Envase", items, footer=[("pencil-outline", "Tara de envases y bandejas", self.editar_envases)])

    def editar_envases(self):
        from ui.common import confirm, pick_dialog

        def quitar(e):
            def go():
                _sql(lambda: D.open_db().quitar_envase(e["id"]), aviso="No se pudo quitar el envase.")
                self.envase_al_dia(e["id"])
                self.editar_envases()
            confirm("Quitar envase", f"¿Quitar «{e['nombre']}»? El historial no cambia.", [("ELIMINAR", go)])
        pick_dialog("Tara de envases y bandejas",
                    [(e["nombre"], f"{C.formato(e['tara'], 2)} g", lambda e=e: self.envase_dialog(e), None,
                      lambda e=e: quitar(e)) for e in envases() if e["id"] is not None],
                    subtitle="Toque uno para cambiarlo. Lo ya guardado en el historial no se altera.",
                    footer=[("plus", "Agregar envase", lambda: self.envase_dialog(None))],
                    empty="No hay envases en la lista.")

    def envase_al_dia(self, envase_id):
        """El envase elegido, si es ese, con su peso de ahora (o «Sin envase» si se quitó)."""
        if self.envase is not self.anterior and self.envase["id"] == envase_id:
            lista = envases()
            self.poner(envase=next((x for x in lista if x["id"] == envase_id), lista[0]))

    def envase_dialog(self, e):
        from ui.common import form_dialog
        box = MDBoxLayout(orientation="vertical", adaptive_height=True, spacing=dp(8))
        n = _campo(Factory.Field, "Nombre del envase", e["nombre"] if e else "")
        t = _campo(NumField, "Peso vacío, uno (g)", f"{e['tara']:.10g}".replace(".", ",") if e else "",
                   input_filter="float")
        box.add_widget(n)
        box.add_widget(t)

        def ok(_):
            try:
                db = D.open_db()
                nuevo = db.cambiar_envase(e["id"], n.text, t.text) if e else db.agregar_envase(n.text, t.text)
            except C.DatoInvalido as exc:
                app().toast(str(exc))
                return False
            except sqlite3.Error as exc:
                import crashguard
                crashguard.quiet(exc, "calculadora: envase")
                app().toast("No se pudo guardar el envase.")
                return False
            if e:
                self.envase_al_dia(e["id"])
            else:
                self.poner(envase=nuevo)              # el recién creado queda elegido
            return None
        form_dialog("Cambiar envase" if e else "Agregar envase", box, ok)


# ====================================================================== historial completo
class HistRow(PlRow):
    cid = NumericProperty(0)
    consulta = ObjectProperty(None, allownone=True)

    def on_consulta(self, _w, x):
        for k, v in fila(x).items() if x else ():
            setattr(self, k, v)

    def on_release(self):
        opciones(self.cid)


class HistScreen(MDScreen):
    """Todas las consultas, en una lista reciclable: solo existen las filas que se ven, y su
    texto se arma recién al aparecer (un historial de miles abre igual de rápido)."""

    def on_pre_enter(self, *_):
        self.ver_lista()

    def ver_lista(self):
        self.todas = historial()
        self.ids.rv.data = [{"cid": x["id"], "consulta": x} for x in self.todas]
        self.ids.nota.clear_widgets()
        n = len(self.todas)
        self.ids.nota.add_widget(lbl((f"{C.formato(n)} consulta{'' if n == 1 else 's'}. " if n else
                                      "Sin consultas guardadas todavía. ") + solo_aqui(), 12.5, False, theme.MUTED))

    copiar_todo = staticmethod(lambda: copiar_todo())


def copiar_todo():
    h = historial()
    if h:
        _copiar(D.texto_historial(h), "Historial copiado")
    else:
        app().toast("Sin consultas guardadas todavía.")


def opciones(cid: int):
    """Tocar una consulta (en la calculadora o en el historial): copiar, usar de nuevo o borrar."""
    from ui.common import confirm, pick_dialog
    x = _sql(lambda: D.open_db().consulta(cid), aviso="No se pudo leer la consulta.")
    if not x:
        return
    nombre = x["datos"].get("nombre") or "Cálculo"

    def usar():
        _screen(CalcScreen, "calculadora").cargar(x["datos"])
        if app().sm.current != "calculadora":
            app().back()

    def borrar():
        _sql(lambda: D.open_db().borrar(cid), aviso="No se pudo borrar.")
        app().sm.current_screen.ver_lista()
    pick_dialog(nombre, [
        ("Copiar", "Con su fecha, datos y resultados", lambda: _copiar(D.texto(x), "Consulta copiada")),
        ("Usar de nuevo", "Pone sus datos en la calculadora", usar),
        ("Borrar", "La quita del historial", lambda: confirm(
            "Borrar consulta", f"¿Borrar «{nombre}» del {D.fecha_texto(x['fecha'])}?", [("ELIMINAR", borrar)]))],
        subtitle=D.fecha_texto(x["fecha"]))


def open_hist():
    _screen(HistScreen, "calculadora_historial")
    app().go("calculadora_historial")


def open_calc():
    _screen(CalcScreen, "calculadora")
    app().go("calculadora")


Builder.load_string(KV)
