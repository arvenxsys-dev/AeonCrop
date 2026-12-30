"""
ui/gps_walk.py
==============
Recorrido por tratamientos (Seguimiento GPS): ir avanzando por una hilera, a pie o en la máquina, y
marcar con un toque dónde empieza y termina cada parcela. La pantalla propone el siguiente límite y
lo va guiando; aquí está lo que no es pantalla (y se prueba sin Kivy):

* qué límites tiene una hilera y cuál toca marcar ahora (`next_target`),
* la marca que sale de las últimas lecturas del GPS (`mark_from`), y su ubicación en el instante del toque con
  las lecturas de ambos lados (en movimiento, 3 s de promedio la dejan ~2 m atrás),
* cuánto corrigió el ajuste a cada límite (`pieces_text`, con lo que trae fit_rows).

Las marcas se guardan con gps_fit.set_mark como las de cabecera y pie: una por punto, aunque el fin de
una parcela sea el inicio de la siguiente. Una marca tomada en movimiento tiene más error que una
quieta; el ajuste la pondera por su precisión (gps_fit.PIECE_S).
"""
from __future__ import annotations

import gps_fit as G
import trial_design as T

NEAR_M = 6.0         # a esta distancia del punto propuesto, el teléfono vibra una vez («ya casi»)
WINDOW_S = 3.0       # una marca promedia las lecturas de estos últimos segundos (en movimiento no se puede esperar 30 s)
KEEP_S = 25.0        # lecturas recientes que se guardan
DESPUES_S = 5.0                # se esperan estos segundos de lecturas después del toque para ubicar la marca


# ------------------------------------------------------------------ qué límite toca
def row_targets(d: dict, row: int) -> list[dict]:
    """Los límites de una hilera, de la cabecera al pie: cabecera, inicio y fin de cada parcela, pie."""
    return [t for t in G.targets(d, plots=True) if t["row"] == row]


def keys_of(t: dict) -> list[str]:
    """Las claves de un punto (el fin de una parcela y el inicio de la siguiente son un solo punto)."""
    return [t["key"], *t.get("also", [])]


def is_marked(ms: dict, t: dict) -> bool:
    return any(k in ms for k in keys_of(t))


def next_target(d: dict, row: int, ms: dict, skipped=()) -> dict | None:
    """El siguiente límite sin marcar de la hilera (en el orden en que se recorre), o None."""
    # el orden lo da Datos: en el sentido en que se avanza (de ida y vuelta); lo saltado cuenta como hecho
    ms2 = dict(ms, **{k: {"key": k, "t": ""} for k in skipped if k not in ms})
    g = G.next_target(d, ms2, row)
    return g if g and g["row"] == row else None


def advance_row(d: dict, row: int, ms: dict, skipped=()) -> int:
    """La hilera en que seguir: la misma mientras le quede algo; al completarla, la vecina que propone Datos."""
    if next_target(d, row, ms, skipped):
        return row
    g = G.next_target(d, dict(ms, **{k: {"key": k, "t": ""} for k in skipped if k not in ms}))
    return g["row"] if g else row


def progress(d: dict, row: int, ms: dict) -> tuple[int, int]:
    """(marcados, total) de la hilera."""
    ts = row_targets(d, row)
    return sum(is_marked(ms, t) for t in ts), len(ts)


def first_row_pending(d: dict, ms: dict, skipped=()) -> int:
    """La primera hilera con algún límite por marcar (o la primera, si todo está marcado)."""
    n = len(d.get("rows") or [])
    return next((i for i in range(n) if next_target(d, i, ms, skipped)), 0)


def label(t: dict) -> str:
    """«Inicio de T2 · Rep. 3 · Hilera 669»."""
    return t["label"]


# ------------------------------------------------------------------ guiar
def predicted(geo: dict | None, t: dict):
    """(lat, lon) donde debería estar el límite según la ubicación del ensayo (con su ajuste por tramos)."""
    if not geo:
        return None
    return T.to_latlon(geo, *T.warp(geo, t["row"], t["u"], t["v"]))


def guide(me: tuple, point: tuple) -> tuple[float, float]:
    """(metros, rumbo en grados) desde mi posición al punto."""
    return G.distance_m(me[0], me[1], *point), G.bearing_deg(me[0], me[1], *point)


RUMBOS = ("norte", "noreste", "este", "sureste", "sur", "suroeste", "oeste", "noroeste")


def rumbo(bearing: float) -> str:
    """Punto cardinal (Roboto no trae las flechas ↑↗→: salían cuadros; la flecha de la pantalla es un ícono)."""
    return RUMBOS[int((bearing + 22.5) % 360 // 45)]


# ------------------------------------------------------------------ la marca
def recent_window(fixes: list, now: float, secs: float = WINDOW_S) -> list:
    """Las lecturas [(lat, lon, precisión, t)] de los últimos `secs` segundos."""
    return [f for f in fixes if 0 <= now - f[3] <= secs]


def _fx(f) -> list:
    return [round(f[3], 2), round(f[0], 7), round(f[1], 7), round(float(f[2]), 2)]


def mark_from(d: dict, key: str, fixes: list, tap: float) -> dict | None:
    """Guarda la marca `key` con las lecturas de los últimos segundos y devuelve la marca guardada.
    Lleva «tap» (hora exacta del toque) hasta que `finish_mark` la ubica en ese instante con las lecturas
    de después. None sin lecturas."""
    avg = G.average(recent_window(fixes, tap))
    if not avg:
        return None
    G.set_mark(d, key, avg)
    m = G.marks(d)[key]
    m["tap"] = round(tap, 3)
    return m


def finish_mark(d: dict, key: str, fixes: list) -> str:
    """Ubica la marca en el instante del toque con las lecturas de ambos lados (G.average_moving) y deja de
    guardar el tiempo del toque: la marca queda como cualquiera (sin lecturas sueltas que viajen al sincronizar).
    Devuelve «mov» (ubicada), «quieta» (faltan lecturas: queda el promedio, conviene marcar quieto) o «» (no hay marca)."""
    m = G.marks(d).get(key)
    if not m or "tap" not in m:
        return ""
    tap = m.pop("tap")
    mov = G.average_moving(fixes, tap)
    if not mov:
        return "quieta"
    m.update(lat=round(mov["lat"], 8), lon=round(mov["lon"], 8), acc=mov.get("acc", m.get("acc")), n=mov.get("n", m.get("n")))
    m["mov"] = True
    return "mov"


def remove_mark(d: dict, t: dict) -> bool:
    """Quita la marca de un punto (por cualquiera de sus claves). True si había."""
    hit = [k for k in keys_of(t) if k in G.marks(d)]
    for k in hit:
        G.set_mark(d, k, None)
    return bool(hit)


# ------------------------------------------------------------------ cuánto corrigió el ajuste
def pieces_text(r: dict) -> str:
    """Resumen de fit_rows()["pieces"]: cuántos metros pedían correr las marcas y cuántos se corrieron."""
    ps = [p for p in (r.get("pieces") or []) if p.get("used", True)]
    if not ps:
        return ""
    f = lambda v: f"{v:.1f}".replace(".", ",")          # noqa: E731
    n = len(ps)
    pid = sum(abs(p["asked"]) for p in ps) / n
    apl = sum(abs(p["applied"]) for p in ps) / n
    mx = max(abs(p["applied"]) for p in ps)
    modo = ("«tal cual»: se usó todo lo medido" if r.get("pieces_full")
            else "según la precisión de cada marca (por prudencia, el GPS del teléfono se equivoca más que el diseño)")
    return (f"{n} límite{'s' if n != 1 else ''} de parcela: las marcas pedían correr {f(pid)} m en promedio y se corrieron "
            f"{f(apl)} m (máx. {f(mx)} m), {modo}.")


# ------------------------------------------------------------------ cambios de hileras con marcas GPS
def rows_locked(d: dict) -> bool:
    """Las marcas GPS se guardan por posición de hilera («0:head», «3:p:T2|1#0:a»): mover, insertar, duplicar o
    eliminar hileras las dejaría en la hilera equivocada. Con marcas, esos cambios no se hacen."""
    return bool(G.marks(d))


def rows_locked_text(d: dict, what: str) -> str:
    n = len(G.marks(d))
    return (f"«{d.get('name', 'El ensayo')}» tiene {n} marca{'s' if n != 1 else ''} GPS guardadas por posición de "
            f"hilera. {what} las dejaría en la hilera equivocada y el próximo ajuste movería mal el ensayo, así que "
            "por ahora no se puede. Puede agregar hileras al final, o quitar las marcas en «Ajustar con GPS» "
            "(Mapa de ensayos) y volver a marcar después.")
