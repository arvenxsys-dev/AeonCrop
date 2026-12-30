"""Una pasada de cosecha anotada mientras se sincroniza no se pierde (= tests/test_diseno_sync_carrera.py)."""
import threading

import cosecha as K
from test_diseno_sync_carrera import DriveLento


def _con_pasadas(st, uid, n):
    s = st.get(uid)
    s["passes"].append({"uid": f"p{n}", "date": f"2026-12-{n + 1:02d}", "note": str(n), "updated": K.now(),
                        "deleted": False})
    st.save(K.normalize(s))


def _notas(s):
    return {p["note"] for p in s["passes"]}


def test_pasada_anotada_mientras_baja_de_drive(tmp_path):
    st = K.Store(str(tmp_path))
    st.save(K.normalize({"uid": "abc", "name": "Ensayo", "passes": []}))
    drive = DriveLento()
    st.sync(drive)
    s = st.get("abc")
    s["name"] = "Ensayo 2"                                      # hay algo que juntar en esta sincronización
    st.save(s)
    drive.antes = lambda: _con_pasadas(st, "abc", 1)
    st.sync(drive)
    assert "1" in _notas(st.get("abc")), "la sincronización pisó la pasada"
    st.sync(drive)
    otro = K.Store(str(tmp_path / "otro"))
    otro.sync(drive)
    assert "1" in _notas(otro.get("abc"))


def test_pasadas_seguidas_con_la_sincronizacion_corriendo(tmp_path):
    st = K.Store(str(tmp_path))
    st.save(K.normalize({"uid": "abc", "name": "Ensayo", "passes": []}))
    drive, listo, fallas = DriveLento(), threading.Event(), []

    def sincroniza():
        try:
            while not listo.is_set():
                K.Store(str(tmp_path)).sync(drive)
        except Exception as exc:  # noqa: BLE001
            fallas.append(exc)
    h = threading.Thread(target=sincroniza, daemon=True)
    h.start()
    try:
        for i in range(28):
            _con_pasadas(st, "abc", i)
    finally:
        listo.set()                                             # si algo falla, el hilo no queda andando
        h.join(20)
    assert not fallas and not h.is_alive()
    assert _notas(st.get("abc")) == {str(i) for i in range(28)}
