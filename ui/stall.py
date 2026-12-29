"""
ui/stall.py
===========
Detector de pausas de la pantalla («pegada a ratos»): el registro de Tiempos mide cada operación,
pero no cuándo la pantalla se queda sin responder ni qué la detuvo.

Cada 0,1 s la pantalla marca «aquí estoy». Un hilo vigía mira esa marca: si pasa de VIGIA_S sin
cambiar, copia dónde está parado el hilo de la pantalla (qué función y qué línea; p. ej. esperando
la base de datos mientras sincroniza). Cuando la pantalla vuelve, anota en Tiempos una línea:

    ui.pausa · 1.2 s · pantalla muestreo · sincronizando · database.py:398 query < sampling.py:120 refresh

Ajustes › Registro de errores › Tiempos. Cuesta unos microsegundos por segundo; nunca lanza errores.
"""
from __future__ import annotations

import os
import sys
import threading
import time

import perf

LIMITE_S = .3        # una pausa de esto o más se anota
VIGIA_S = .15        # desde cuánto sin marca el vigía copia dónde está parada la pantalla
MAX_AVISOS = 80      # por apertura (un teléfono muy ocupado no llena el registro)
PROFUNDIDAD = 4      # funciones de la pila que se anotan, de la más interna a la que la llamó
LARGA_S = 20         # más que esto: el teléfono estaba dormido o la app minimizada, no es una pausa
_RUIDO = ("/kivy/", "/kivymd/", "/threading.py", "/ui/stall.py")     # los reloj y los hilos no dicen nada


def pila(frame, profundidad: int = PROFUNDIDAD) -> str:
    """«database.py:398 query < sampling.py:120 refresh»: dónde está parado un hilo."""
    out = []
    while frame is not None and len(out) < profundidad:
        ruta = frame.f_code.co_filename.replace("\\", "/")
        if not any(r in ruta for r in _RUIDO):
            out.append(f"{os.path.basename(ruta)}:{frame.f_lineno} {frame.f_code.co_name}")
        frame = frame.f_back
    return " < ".join(out)


class Vigia:
    def __init__(self, hilo: int | None = None, contexto=None, limite: float = LIMITE_S, vigia: float = VIGIA_S):
        self.hilo = hilo or threading.get_ident()      # el hilo de la pantalla
        self.contexto, self.limite, self.vigia = contexto, limite, vigia
        self.ultima = time.monotonic()
        self.copias: list[str] = []
        self.avisos = 0
        self.dormida = False                           # visto minimizada durante la pausa

    def marca(self) -> None:
        """La pantalla respondió (lo llama su reloj)."""
        ahora = time.monotonic()
        gap, self.ultima = ahora - self.ultima, ahora
        copias, self.copias, dormida, self.dormida = self.copias, [], self.dormida, False
        if gap < self.limite or gap > LARGA_S or dormida or self.avisos >= MAX_AVISOS:
            return
        self.avisos += 1
        # la copia más repetida es la que más tiempo la detuvo
        donde = max(set(copias), key=copias.count) if copias else "sin detalle (más corta que el vigía)"
        extra = " · ".join(x for x in (self._contexto(), donde) if x)
        perf.record("ui.pausa", gap * 1000, extra)

    def vigilar(self) -> None:
        """Una vuelta del vigía (cada VIGIA_S, en su propio hilo)."""
        if time.monotonic() - self.ultima < self.vigia:
            return
        try:
            import background
            self.dormida = self.dormida or background.paused
        except Exception:  # noqa: BLE001
            pass
        frame = sys._current_frames().get(self.hilo)
        if frame is not None and len(self.copias) < 40:
            self.copias.append(pila(frame))

    def _contexto(self) -> str:
        try:
            return self.contexto() if self.contexto else ""
        except Exception:  # noqa: BLE001
            return ""


_vigia: Vigia | None = None


def _contexto_app() -> str:
    from kivymd.app import MDApp
    a = MDApp.get_running_app()
    return " · ".join(x for x in (f"pantalla {a.sm.current}", "sincronizando" if getattr(a, "_syncing", False) else "")
                      if x)


def start() -> None:
    """Una vez, en el hilo de la pantalla (después de que la app arrancó)."""
    global _vigia
    if _vigia is not None:
        return
    try:
        from kivy.clock import Clock
        _vigia = Vigia(contexto=_contexto_app)
        Clock.schedule_interval(lambda *_: _vigia.marca(), .1)

        def hilo():
            while True:
                time.sleep(_vigia.vigia)
                _vigia.vigilar()
        threading.Thread(target=hilo, daemon=True).start()
    except Exception as exc:  # noqa: BLE001
        print("detector de pausas:", exc)
