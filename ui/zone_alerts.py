"""
ui/zone_alerts.py
=================
Avisos en terreno (Seguimiento GPS): al ir caminando o en la máquina por un ensayo, suena y vibra el
teléfono cuando se pasa de un tratamiento a otro, a un borde o fuera del ensayo, y la pantalla dice
en cuál se está.

* `ZoneTracker`: de las lecturas del GPS saca en qué parcela se está y cuándo cambió. Una parcela es
  un tratamiento y una repetición (puede abarcar varias hileras); lo que no es parcela (borde,
  drenaje, vacío…) cuenta como un solo tipo de zona. Para no avisar por el «bailoteo» del GPS (±2 a
  5 m), un cambio se confirma con varias lecturas seguidas y se ignoran las de mala precisión. Puro
  Python (sin Kivy): se prueba con caminatas simuladas.
* `Alerts`: el sonido (ToneGenerator de Android) y la vibración (Vibrator). Usa el permiso VIBRATE
  que la app ya tiene; no pide nada nuevo. Fuera de Android no hace nada. Nunca lanza errores.
* Lo elegido (avisos, sonido, vibración) queda solo en el teléfono.

La precisión del GPS del teléfono limita lo exacto que es el aviso: puede llegar unos metros antes o
después del límite real. Con las marcas de inicio y fin de las hileras (gps_fit) el ensayo queda
bien puesto; un límite por tratamiento medido en terreno lo afinaría más.
"""
from __future__ import annotations

import math
import time

from platform_utils import IS_ANDROID, global_get, global_set

MAX_ACC = 10.0       # lecturas con más error que esto (m) no sirven para saber en qué parcela se está
CONFIRMAR = 2        # lecturas seguidas en la zona nueva para avisar (fuera del ensayo: FUERA)
FUERA = 3
BONO_FILA = 1.0      # m de ventaja para seguir en la hilera por donde se viene (el GPS baila más que el ancho de una hilera)
ENFRIAR_S = 3.0      # entre dos avisos del mismo ensayo, al menos esto
PREFS = "gps_avisos"
NO_PARCELA = {"borde": "Borde", "sinplanta": "Sin planta", "libre": "Zona libre", "vacio": "Vacío",
              "chicote": "Chicote", "drain": "Drenaje"}


# ------------------------------------------------------------------ geometría (metros)
def _dentro(poly, x, y) -> bool:
    dentro, j = False, len(poly) - 1
    for i, (xi, yi) in enumerate(poly):
        xj, yj = poly[j]
        if (yi > y) != (yj > y) and x < (xj - xi) * (y - yi) / (yj - yi) + xi:
            dentro = not dentro
        j = i
    return dentro


def _dist_seg(px, py, ax, ay, bx, by) -> float:
    dx, dy = bx - ax, by - ay
    t = 0.0 if dx == dy == 0 else max(0.0, min(1.0, ((px - ax) * dx + (py - ay) * dy) / (dx * dx + dy * dy)))
    return math.hypot(px - ax - t * dx, py - ay - t * dy)


def distancia(poly, x, y) -> float:
    """0 si el punto está dentro del polígono; si no, la distancia a su borde."""
    if _dentro(poly, x, y):
        return 0.0
    return min(_dist_seg(x, y, *poly[i - 1], *poly[i]) for i in range(len(poly)))


# ------------------------------------------------------------------ en qué zona se está
class ZoneTracker:
    """shapes: [(tramo, polígono)] con el tramo de trial_design.footprint (kind, code, rep…) y el
    polígono [(x, y)] en metros. d: el diseño (nombres de tratamientos y repeticiones)."""

    def __init__(self, shapes: list, d: dict | None = None):
        self.d = d or {}
        self.shapes = []
        for sh, poly in shapes:
            xs, ys = [p[0] for p in poly], [p[1] for p in poly]
            self.shapes.append((self.clave(sh), sh, poly, (min(xs), min(ys), max(xs), max(ys))))
        self.actual = None            # (clave, tramo) confirmado; None = fuera del ensayo
        self.fila = None              # hilera por donde se viene (para no saltar a la vecina por el «bailoteo»)
        self.sin_dato = True
        self.candidata, self.n = None, 0
        self.ultimo = 0.0

    def seguir(self, otro) -> None:
        """Sigue donde iba `otro` (el mismo ensayo vuelto a dibujar, p. ej. después de marcar): sin esto
        avisaría de nuevo «Entras al ensayo» sin haber salido."""
        if otro:
            self.actual, self.fila, self.sin_dato, self.ultimo = otro.actual, otro.fila, otro.sin_dato, otro.ultimo

    @staticmethod
    def clave(sh: dict):
        return ("plot", sh.get("code", ""), sh.get("rep", 0)) if sh.get("kind") == "plot" else (sh.get("kind"),)

    def zona(self, x: float, y: float, tol: float):
        """La zona más cercana a (x, y) a menos de `tol` metros, o None."""
        mejor = None
        for clave, sh, poly, (x0, y0, x1, y1) in self.shapes:
            if x < x0 - tol or x > x1 + tol or y < y0 - tol or y > y1 + tol:
                continue
            dist = distancia(poly, x, y)
            if dist > tol:
                continue
            puntaje = dist - (BONO_FILA if sh.get("row") == self.fila else 0.0)
            if mejor is None or puntaje < mejor[0]:
                mejor = (puntaje, clave, sh)
        return (mejor[1], mejor[2]) if mejor else None

    def nombre(self, zona) -> str:
        """«T2 · Rep. 4», «T3 (testigo)», «Borde»."""
        if zona is None:
            return "fuera del ensayo"
        clave, sh = zona
        if clave[0] != "plot":
            return NO_PARCELA.get(clave[0], str(clave[0]).capitalize())
        tr = next((t for t in self.d.get("treatments", []) if t.get("code") == sh.get("code")), None) or {}
        reps = self.d.get("reps") or []
        rep = reps[sh["rep"]]["name"] if len(reps) > 1 and sh.get("rep", 0) < len(reps) else ""
        txt = " · ".join(x for x in (sh.get("code") or "", rep) if x)
        if any(w in f"{tr.get('name', '')} {sh.get('code', '')}".lower() for w in ("testigo", "control")):
            txt += " (testigo)"
        return txt

    def actualizar(self, x: float, y: float, acc: float, ahora: float | None = None) -> dict | None:
        """Una lectura del GPS. Devuelve un aviso {tipo, texto, zona, antes} si cambió la zona."""
        if acc is None or acc > MAX_ACC:
            return None
        ahora = time.monotonic() if ahora is None else ahora
        zona = self.zona(x, y, tol=max(1.5, min(acc, 6.0)))
        clave = zona[0] if zona else None
        if not self.sin_dato and clave == (self.actual[0] if self.actual else None):
            self.candidata, self.n = None, 0
            return None
        if clave != self.candidata:
            self.candidata, self.n = clave, 0
        self.n += 1
        if self.n < (FUERA if zona is None else CONFIRMAR):
            return None
        antes, primera = self.actual, self.sin_dato
        self.actual, self.sin_dato, self.candidata, self.n = zona, False, None, 0
        self.fila = zona[1].get("row") if zona else None
        if primera and zona is None:
            return None                                   # parte afuera: no hay nada que avisar
        if ahora - self.ultimo < ENFRIAR_S and not primera:
            return self._aviso(zona, antes, callar=True)  # cambia el estado, pero sin sonar de nuevo
        self.ultimo = ahora
        return self._aviso(zona, antes)

    def _aviso(self, zona, antes, callar: bool = False) -> dict:
        nuevo, viejo = self.nombre(zona), self.nombre(antes) if antes else None
        if zona is None:
            tipo, texto = "fuera", "Sales del ensayo"
        elif zona[0][0] != "plot":
            tipo = "borde"
            texto = (f"Entras al ensayo · {nuevo}" if antes is None else
                     f"{nuevo} · sales de {viejo}" if antes[0][0] == "plot" else nuevo)
        elif antes is None:
            tipo, texto = "entra", f"Entras al ensayo · {nuevo}"
        elif antes[0][0] != "plot":
            tipo, texto = "entra", f"Estás en {nuevo}"
        else:
            tipo, texto = "cambia", f"Pasas de {viejo} a {nuevo}"
        return {"tipo": tipo, "texto": texto, "zona": nuevo, "antes": viejo, "callar": callar}


# ------------------------------------------------------------------ sonido y vibración
# tipo -> (tonos: [(nombre Android, ms)], vibración: [pausa, vibra, pausa, vibra…] en ms)
PATRONES = {
    "entra": ([("TONE_PROP_BEEP", 180)], [0, 140]),
    "cambia": ([("TONE_PROP_BEEP2", 150), ("TONE_PROP_BEEP2", 150)], [0, 120, 100, 120]),
    "borde": ([("TONE_PROP_NACK", 450)], [0, 450]),
    "cerca": ([("TONE_PROP_PROMPT", 160)], [0, 70]),                  # recorrido: ya casi en el límite que sigue
    "marca": ([("TONE_PROP_ACK", 220)], [0, 200]),                    # recorrido: marca tomada
    "fuera": ([("TONE_PROP_BEEP", 120), ("TONE_PROP_BEEP", 120), ("TONE_PROP_BEEP", 120)], [0, 90, 80, 90, 80, 90]),
}


def prefs() -> dict:
    """{«on», «sound», «vibrate»}: lo que la persona dejó (por defecto, todo encendido)."""
    p = global_get(PREFS)
    p = p if isinstance(p, dict) else {}
    return {k: bool(p.get(k, True)) for k in ("on", "sound", "vibrate")}


def set_pref(key: str, value: bool) -> dict:
    p = prefs()
    p[key] = bool(value)
    global_set(PREFS, p)
    return p


class Alerts:
    """Hace sonar y vibrar el teléfono. `fire(tipo)` devuelve True si hizo algo."""

    def __init__(self):
        self._tono = self._vib = None

    def fire(self, tipo: str, sound: bool = True, vibrate: bool = True) -> bool:
        if tipo not in PATRONES or not (sound or vibrate) or not IS_ANDROID:
            return False
        tonos, vib = PATRONES[tipo]
        hecho = False
        try:
            if sound:
                hecho |= self._sonar(tonos)
            if vibrate:
                hecho |= self._vibrar(vib)
        except Exception as exc:  # noqa: BLE001 (un aviso nunca debe cerrar la app)
            import crashguard
            crashguard.quiet(exc, "avisos en terreno")
        return hecho

    def _sonar(self, tonos) -> bool:
        from jnius import autoclass  # type: ignore
        TG = autoclass("android.media.ToneGenerator")
        if self._tono is None:
            self._tono = TG(3, 100)                       # volumen de «multimedia», al máximo del tono
        from kivy.clock import Clock
        espera = 0.0
        for nombre, ms in tonos:
            codigo = getattr(TG, nombre, None)
            if codigo is None:
                continue
            Clock.schedule_once(lambda *_, c=codigo, m=ms: self._tono.startTone(c, m), espera)
            espera += (ms + 90) / 1000
        return True

    def _vibrar(self, patron) -> bool:
        from jnius import autoclass  # type: ignore
        if self._vib is None:
            ctx = autoclass("org.kivy.android.PythonActivity").mActivity
            self._vib = ctx.getSystemService(autoclass("android.content.Context").VIBRATOR_SERVICE)
        if self._vib is None or not self._vib.hasVibrator():
            return False
        try:
            VE = autoclass("android.os.VibrationEffect")
            self._vib.vibrate(VE.createWaveform(patron, -1))
        except Exception:  # noqa: BLE001 (sin forma de onda: una sola vibración larga)
            self._vib.vibrate(int(sum(patron[1::2]) or 150))
        return True


def keep_awake(on: bool) -> None:
    """Mantiene la pantalla encendida mientras se camina o se maneja (si no, se apagan los avisos)."""
    if not IS_ANDROID:
        return
    try:
        from android.runnable import run_on_ui_thread  # type: ignore
        from jnius import autoclass  # type: ignore

        @run_on_ui_thread
        def _poner():
            ventana = autoclass("org.kivy.android.PythonActivity").mActivity.getWindow()
            (ventana.addFlags if on else ventana.clearFlags)(128)        # FLAG_KEEP_SCREEN_ON
        _poner()
    except Exception as exc:  # noqa: BLE001
        print("pantalla encendida:", exc)
