"""
calculadora.py
==============
Calculadora de rendimiento: cuánta fruta hay por planta o por superficie a partir de una
pesada (o de frutos contados × peso por fruto). Son dos modos distintos:

    neto (g)          = bruto (g) − n.º de envases × tara (g)      · o frutos × g por fruto
    planta:      g/planta = neto ÷ plantas      kg/ha = g/planta ÷ 1000 × plantas/ha
    superficie:  g/m²     = neto ÷ (largo × ancho entre hileras)    kg/ha = g/m² × 10
    plantas/ha        = 10000 ÷ (m entre hileras × m entre plantas)

Un cálculo es un dict que se puede guardar como JSON (los números, como se digitaron):

    nombre, modo («planta» o «superficie»)
    bruto, unidad («g» o «kg»), envase ({nombre, tara} o None), envases (cantidad; vacío = 1)
    frutos, peso_fruto                       solo si «bruto» está vacío; sin descuento de envase
    plantas, plantas_ha                      modo planta; plantas_ha es opcional…
    entre_hileras, entre_plantas             …y si está vacío sale de este marco (m)
    largo, ancho                             modo superficie (m)

El envase va copiado en el cálculo: cambiar la lista de envases no altera los ya hechos.
No guarda nada: cada pantalla guarda sus cálculos y envases en el propio equipo.
Puro Python (sin Kivy). Casos de prueba comunes con la web: tests/calculadora_casos.json
"""
from __future__ import annotations

import math
import re
from decimal import ROUND_HALF_UP, Decimal

MODOS = {"planta": "Por planta", "superficie": "Por superficie"}
UNIDADES = {"g": 1, "kg": 1000}
ENVASES = [                                 # valores iniciales; la persona edita su lista
    {"nombre": "Sin envase", "tara": 0},
    {"nombre": "Bandejón amarillo", "tara": 730},
    {"nombre": "Clamshell sushi", "tara": 28},
    {"nombre": "Bandeja pollo", "tara": 37.6},
    {"nombre": "Bandeja negra", "tara": 35.4},
]
RESULTADOS = ("bruto_g", "descuento_g", "neto_g", "g_planta", "plantas_ha", "m2", "g_m2", "kg_ha", "t_ha")


class DatoInvalido(ValueError):
    """Dato que falta o no sirve; el texto es el mensaje para la persona."""


# ====================================================================== números
def vacio(v) -> bool:
    return v is None or (isinstance(v, str) and not v.strip())


def numero(v, nombre: str = "El dato") -> float | None:
    """Número digitado: «8,63», «8.63», «1.845,5». Vacío: None.

    «1.845» puede ser 1845 o 1,845 (mil veces menos): no se adivina, se pide aclarar."""
    if vacio(v):
        return None
    if isinstance(v, (int, float)) and not isinstance(v, bool):
        n = float(v)
    else:
        s = re.sub(r"\s", "", str(v)).replace("−", "-")
        if re.fullmatch(r"-?[1-9]\d{0,2}\.\d{3}", s):
            raise DatoInvalido(f"{nombre}: escribe {s.replace('.', '')} o {s.replace('.', ',')}, sin punto")
        if re.fullmatch(r"-?[1-9]\d{0,2}(\.\d{3})+(,\d*)?", s):
            s = s.replace(".", "")
        s = s.replace(",", ".")
        if not re.fullmatch(r"-?([0-9]+\.?[0-9]*|\.[0-9]+)", s):
            raise DatoInvalido(f"{nombre}: no es un número")
        n = float(s)
    if not math.isfinite(n):
        raise DatoInvalido(f"{nombre}: no es un número")
    return n


def _positivo(v, nombre: str, entero: bool = False) -> float:
    n = numero(v, nombre)
    if n is None:
        raise DatoInvalido(f"{nombre}: falta el dato")
    if n <= 0:
        raise DatoInvalido(f"{nombre}: debe ser mayor que 0")
    if entero and n != int(n):
        raise DatoInvalido(f"{nombre}: debe ser un número entero")
    return n


def formato(v, decimales: int = 1) -> str:
    """Formato chileno, sin ceros de más: 4761.905 → «4.761,9»; 4000 → «4.000»."""
    if v is None:
        return "—"
    d = Decimal(v).quantize(Decimal(1).scaleb(-decimales), ROUND_HALF_UP)   # igual que toFixed en la web
    s = f"{d:,f}"
    if "." in s:
        s = s.rstrip("0").rstrip(".")
    return s.translate(str.maketrans(",.", ".,"))


# ====================================================================== envases
def validar_envase(e: dict) -> dict:
    """{nombre, tara} con la tara como número; DatoInvalido si no sirve."""
    nombre = " ".join(str(e.get("nombre") or "").split())
    if not nombre:
        raise DatoInvalido("El envase necesita un nombre")
    tara = numero(e.get("tara"), f"Tara de {nombre}")
    if tara is None:
        raise DatoInvalido(f"Tara de {nombre}: falta el dato")
    if tara < 0:
        raise DatoInvalido(f"Tara de {nombre}: no puede ser negativa")
    return {"nombre": nombre, "tara": tara}


def validar_envases(lista: list[dict]) -> list[dict]:
    """La lista completa, limpia y sin nombres repetidos; DatoInvalido si algo no sirve."""
    out, vistos = [], set()
    for e in lista:
        e = validar_envase(e)
        k = e["nombre"].lower()
        if k in vistos:
            raise DatoInvalido(f"Ya hay un envase «{e['nombre']}»")
        vistos.add(k)
        out.append(e)
    return out


# ====================================================================== cálculos
def plantas_por_ha(entre_hileras, entre_plantas) -> float:
    return 10000 / (_positivo(entre_hileras, "Metros entre hileras")
                    * _positivo(entre_plantas, "Metros entre plantas"))


def peso_neto(c: dict) -> dict:
    """{bruto_g, descuento_g, neto_g}; con frutos contados, solo neto_g."""
    if vacio(c.get("bruto")):
        if vacio(c.get("frutos")) and vacio(c.get("peso_fruto")):
            raise DatoInvalido("Falta el peso, o los frutos contados y su peso")
        return {"neto_g": _positivo(c.get("frutos"), "Frutos contados", entero=True)
                * _positivo(c.get("peso_fruto"), "Peso por fruto")}
    unidad = c.get("unidad") or "g"
    if unidad not in UNIDADES:
        raise DatoInvalido("El peso va en g o kg")
    bruto = _positivo(c["bruto"], "Peso") * UNIDADES[unidad]
    descuento = 0.0
    if c.get("envase"):
        tara = validar_envase(c["envase"])["tara"]
        if tara:
            n = 1 if vacio(c.get("envases")) else _positivo(c["envases"], "Cantidad de envases", entero=True)
            descuento = n * tara
    if descuento >= bruto:
        raise DatoInvalido(f"El descuento de envases ({formato(descuento)} g) es igual o mayor que "
                           f"el peso ({formato(bruto)} g)")
    return {"bruto_g": bruto, "descuento_g": descuento, "neto_g": bruto - descuento}


def calcular(c: dict) -> dict:
    """Todos los RESULTADOS (None los que no corresponden), más «ok» y «mensaje».

    Con un dato malo: ok False, el motivo en «mensaje» y ningún resultado. En modo planta sin
    plantas/ha: ok True, kg/ha y t/ha en None y «mensaje» avisa qué falta."""
    r = dict.fromkeys(RESULTADOS)
    r.update(ok=True, mensaje="")
    try:
        modo = c.get("modo")
        if modo not in MODOS:
            raise DatoInvalido("Elige por planta o por superficie")
        r.update(peso_neto(c))
        if modo == "planta":
            r["g_planta"] = r["neto_g"] / _positivo(c.get("plantas"), "Número de plantas", entero=True)
            if not vacio(c.get("plantas_ha")):
                r["plantas_ha"] = _positivo(c["plantas_ha"], "Plantas por hectárea")
            else:
                # un dato del marco malo se avisa aunque el otro todavía falte
                for k, nombre in (("entre_hileras", "Metros entre hileras"),
                                  ("entre_plantas", "Metros entre plantas")):
                    if not vacio(c.get(k)):
                        _positivo(c[k], nombre)
                if not vacio(c.get("entre_hileras")) and not vacio(c.get("entre_plantas")):
                    r["plantas_ha"] = plantas_por_ha(c["entre_hileras"], c["entre_plantas"])
            if r["plantas_ha"] is None:
                r["mensaje"] = "Para kg/ha faltan las plantas por hectárea o el marco"
            else:
                r["kg_ha"] = r["g_planta"] / 1000 * r["plantas_ha"]
        else:
            r["m2"] = (_positivo(c.get("largo"), "Largo recogido")
                       * _positivo(c.get("ancho"), "Ancho entre hileras"))
            r["g_m2"] = r["neto_g"] / r["m2"]
            r["kg_ha"] = r["g_m2"] * 10
        if r["kg_ha"] is not None:
            r["t_ha"] = r["kg_ha"] / 1000
    except DatoInvalido as e:
        return {**dict.fromkeys(RESULTADOS), "ok": False, "mensaje": str(e)}
    return r


# ====================================================================== texto para copiar
def texto(c: dict) -> str:
    """Un cálculo con sus datos y resultados, para pegar en un mensaje."""
    r = calcular(c)
    out = [" ".join(str(c.get("nombre") or "").split()) or "Cálculo"]
    if not r["ok"]:
        return "\n".join(out + [f"Sin resultado. {r['mensaje']}"])
    out[0] += f" · {MODOS[c['modo']]}"
    neto = f"Peso neto: {formato(r['neto_g'])} g"
    if r["bruto_g"] is None:
        neto += f" ({formato(numero(c['frutos']))} frutos × {formato(numero(c['peso_fruto']), 2)} g)"
    elif r["descuento_g"]:
        e = validar_envase(c["envase"])
        n = 1 if vacio(c.get("envases")) else numero(c["envases"])
        neto += (f" (bruto {formato(r['bruto_g'])} g − {formato(n)} × {e['nombre']} de "
                 f"{formato(e['tara'], 2)} g)")
    out.append(neto)
    if c["modo"] == "planta":
        linea = f"Plantas: {formato(numero(c['plantas']))}"
        if r["plantas_ha"] is not None:
            linea += f" · {formato(r['plantas_ha'])} plantas/ha"
        out += [linea, f"{formato(r['g_planta'])} g/planta"]
    else:
        out += [f"Superficie: {formato(r['m2'], 2)} m² ({formato(numero(c['largo']), 2)} m × "
                f"{formato(numero(c['ancho']), 2)} m)", f"{formato(r['g_m2'])} g/m²"]
    if r["kg_ha"] is not None:
        out += [f"{formato(r['kg_ha'])} kg/ha", f"{formato(r['t_ha'], 2)} t/ha"]
    return "\n".join(out)


def texto_lista(calculos: list[dict]) -> str:
    return "\n\n".join(texto(c) for c in calculos)
