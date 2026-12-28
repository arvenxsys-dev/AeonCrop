"""
ui/calc_ui.py
=============
Calculadora de rendimiento (Rendimiento › Calculadora): cuánta fruta hay por planta o por
superficie a partir de una pesada, descontando el envase, o de frutos contados.

Las cuentas, los mensajes y el texto para copiar salen de calculadora.py; aquí solo está la
pantalla. La lista de cálculos, los envases y las últimas plantas/ha quedan únicamente en este
equipo (platform_utils.global_set): no van a Drive ni a la sincronización.
"""
from __future__ import annotations

from kivy.factory import Factory
from kivy.lang import Builder
from kivy.metrics import dp
from kivy.properties import StringProperty
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.screen import MDScreen

import calculadora as C
from platform_utils import global_get, global_set
from ui import theme
from ui.plantas_ui import PlRow, _screen, app, buttons, card, lbl, pills_row, section
from ui.theme import c

ACCENT = "#2F7F92"
GREEN = "#1F3B2D"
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
"""


# ====================================================================== lo guardado en el equipo
def _lista(key: str) -> list[dict]:
    v = global_get(key)
    return [dict(x) for x in v if isinstance(x, dict)] if isinstance(v, list) else []


def calculos() -> list[dict]:
    return _lista("calc_lista")


def guardar_calculos(lista: list[dict]) -> None:
    global_set("calc_lista", lista)


def envases() -> list[dict]:
    """La lista de la persona o, si nunca la ha cambiado, la inicial."""
    if global_get("calc_envases") is None:
        return [dict(e) for e in C.ENVASES]
    try:
        return C.validar_envases(_lista("calc_envases"))
    except C.DatoInvalido:
        return [dict(e) for e in C.ENVASES]


def guardar_envases(lista: list[dict]) -> list[dict]:
    lista = C.validar_envases(lista)
    global_set("calc_envases", lista)
    return lista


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
        self.envase = envases()[0] if envases() else None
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
        if not self.contar and self.envase and self.envase["tara"]:
            out.append("envases")
        if self.modo == "superficie":
            return out + ["largo", "ancho"]
        return out + ["plantas", *(MARCO if self.por_marco else ("plantas_ha",))]

    def calculo(self) -> dict:
        d = {"modo": self.modo, **{k: self.v.get(k, "").strip() for k in self.visibles()}}
        if not self.contar:
            d.update(unidad=self.unidad, envase=dict(self.envase) if self.envase else None)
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
            b = Factory.GhostButton(icon="basket-outline", text="Envase: " + (
                "(elegir)" if not e else f"{e['nombre']} · {C.formato(e['tara'], 2)} g" if e["tara"] else e["nombre"]))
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

    # ------------------------------------------------------------ lista de cálculos
    def ver_lista(self):
        self.lista.clear_widgets()
        cs = calculos()
        if not cs:
            self.lista.add_widget(lbl("Sin cálculos guardados todavía.", 12.5, False, theme.MUTED, "center"))
            return
        k = card()
        k.add_widget(section(f"Cálculos guardados · {len(cs)}"))
        for i, x in enumerate(cs):
            r = C.calcular(x)
            por = (f"{C.formato(r['g_planta'])} g/planta" if x.get("modo") == "planta" else
                   f"{C.formato(r['g_m2'])} g/m²") if r["ok"] else r["mensaje"]
            row = PlRow(title=theme_text(x.get("nombre") or "Cálculo"), subtitle=theme_text(por), swatch=c(ACCENT),
                        value=f"{C.formato(r['kg_ha'])} kg/ha" if r["kg_ha"] is not None else "—", value_w=116)
            row.bind(on_release=lambda *_, i=i: self.opciones(i))
            k.add_widget(row)
        k.add_widget(buttons([("Copiar todos", lambda: _copiar(C.texto_lista(calculos()), "Cálculos copiados"), "g")], 42))
        k.add_widget(lbl("Quedan solo en este equipo. Toque uno para copiarlo, usarlo de nuevo o borrarlo.", 12,
                         False, theme.MUTED))
        self.lista.add_widget(k)

    def guardar(self):
        from ui.common import form_dialog
        d = self.calculo()
        r = C.calcular(d)
        if not r["ok"]:
            app().toast(r["mensaje"])
            return
        box = MDBoxLayout(orientation="vertical", adaptive_height=True)
        f = _campo(Factory.Field, "Nombre (opcional)")
        box.add_widget(f)

        def ok(_):
            guardar_calculos([{"nombre": " ".join(f.text.split()), **d}] + calculos())
            self.ver_lista()
            app().toast("Cálculo guardado")
        form_dialog("Guardar cálculo", box, ok)

    def opciones(self, i):
        from ui.common import confirm, pick_dialog
        x = calculos()[i]

        def borrar():
            cs = calculos()
            if x in cs:
                cs.remove(x)
                guardar_calculos(cs)
            self.ver_lista()
        nombre = x.get("nombre") or "Cálculo"
        pick_dialog(nombre, [
            ("Copiar", "Con sus datos y resultados", lambda: _copiar(C.texto(x), "Cálculo copiado")),
            ("Usar de nuevo", "Pone sus datos en la calculadora", lambda: self.cargar(x)),
            ("Borrar", "Lo quita de la lista", lambda: confirm(
                "Borrar cálculo", f"¿Borrar «{nombre}» de la lista?", [("ELIMINAR", borrar)]))])

    def cargar(self, x):
        self.v = {"envases": "1", **{k: str(x.get(k) or "") for k in (
            "bruto", "envases", "frutos", "peso_fruto", "plantas", "plantas_ha", *MARCO, "largo", "ancho") if x.get(k)}}
        self.poner(modo=x["modo"] if x.get("modo") in C.MODOS else "planta", contar=C.vacio(x.get("bruto")),
                   unidad=x.get("unidad") if x.get("unidad") in C.UNIDADES else self.unidad,
                   envase=x.get("envase") or self.envase,
                   por_marco=C.vacio(x.get("plantas_ha")) and any(x.get(k) for k in MARCO))
        self.ids.scroll.scroll_y = 1

    # ------------------------------------------------------------ envases
    def elegir_envase(self):
        from ui.common import pick_dialog
        pick_dialog("Envase", [(e["nombre"], f"{C.formato(e['tara'], 2)} g" if e["tara"] else "Sin descuento",
                                lambda e=e: self.poner(envase=e)) for e in envases()],
                    footer=[("pencil-outline", "Editar envases", self.editar_envases)],
                    empty="No hay envases en la lista.")

    def editar_envases(self):
        from ui.common import confirm, pick_dialog

        def quitar(e):
            def go():
                guardar_envases([x for x in envases() if x["nombre"] != e["nombre"]])
                self.editar_envases()
            confirm("Quitar envase", f"¿Quitar «{e['nombre']}»? Los cálculos guardados no cambian.", [("ELIMINAR", go)])
        pick_dialog("Editar envases", [(e["nombre"], f"{C.formato(e['tara'], 2)} g", lambda e=e: self.envase_dialog(e),
                                        None, lambda e=e: quitar(e)) for e in envases()],
                    subtitle="Toque uno para cambiarlo",
                    footer=[("plus", "Agregar envase", lambda: self.envase_dialog(None))],
                    empty="No hay envases en la lista.")

    def envase_dialog(self, e):
        from ui.common import form_dialog
        box = MDBoxLayout(orientation="vertical", adaptive_height=True, spacing=dp(8))
        n = _campo(Factory.Field, "Nombre del envase", e["nombre"] if e else "")
        t = _campo(NumField, "Peso vacío, uno (g)", f"{e['tara']:g}" if e else "", input_filter="float")
        box.add_widget(n)
        box.add_widget(t)

        def ok(_):
            nuevo = {"nombre": n.text, "tara": t.text}
            lista = envases()
            if e:
                lista = [nuevo if x["nombre"] == e["nombre"] else x for x in lista]
            else:
                lista.append(nuevo)
            try:
                lista = guardar_envases(lista)
            except C.DatoInvalido as exc:
                app().toast(str(exc))
                return False
            limpio = C.validar_envase(nuevo)
            if not e or (self.envase and self.envase["nombre"] == e["nombre"]):
                self.poner(envase=limpio)          # el recién creado, o el que estaba en uso
            return None
        form_dialog("Cambiar envase" if e else "Agregar envase", box, ok)


def theme_text(s: str) -> str:
    """Texto escrito por la persona, sin que «[» se lea como formato."""
    from kivy.utils import escape_markup
    return escape_markup(str(s))


def open_calc():
    _screen(CalcScreen, "calculadora")
    app().go("calculadora")


Builder.load_string(KV)
