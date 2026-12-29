"""Detector de pausas de la pantalla (ui/stall.py): anota cuánto duró y dónde estaba parada."""
import threading
import time

import perf
from ui import stall


def _lento(segundos):
    time.sleep(segundos)


def test_anota_la_pausa_y_dondeestaba_parada():
    perf.reset()
    v = stall.Vigia(contexto=lambda: "pantalla muestreo · sincronizando", limite=.15, vigia=.03)
    v.marca()
    stop = threading.Event()

    def vigia():
        while not stop.is_set():
            time.sleep(.03)
            v.vigilar()
    t = threading.Thread(target=vigia)
    t.start()
    _lento(.4)                                   # la pantalla se queda parada aquí
    stop.set()
    t.join()
    v.marca()
    texto = perf.full_text()
    assert "ui.pausa" in texto and "pantalla muestreo · sincronizando" in texto
    assert "_lento" in texto and "test_stall.py" in texto


def test_lo_corto_lo_largo_y_lo_minimizado_no_se_anotan():
    perf.reset()
    v = stall.Vigia(limite=.15)
    v.ultima -= .05
    v.marca()                                    # normal
    v.ultima -= stall.LARGA_S + 5
    v.marca()                                    # teléfono dormido
    v.ultima -= .5
    v.dormida = True
    v.marca()                                    # minimizada durante la pausa
    assert "ui.pausa" not in perf.full_text()


def test_no_llena_el_registro():
    perf.reset()
    v = stall.Vigia(limite=.15)
    for _ in range(stall.MAX_AVISOS + 20):
        v.ultima -= .3
        v.marca()
    assert perf.full_text().count("ui.pausa ·") <= stall.MAX_AVISOS + 1
    assert v.avisos == stall.MAX_AVISOS
