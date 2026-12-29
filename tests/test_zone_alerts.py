"""Avisos en terreno: en qué parcela se está y cuándo cambió, con caminatas simuladas por el ensayo."""
import json
import math
import os
import random

import pytest

import trial_design as T
from ui import zone_alerts as Z

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LAT, LON = -36.5, -72.1
KX = T.M_LAT * math.cos(math.radians(LAT))


def _diseno():
    return T.normalize(json.load(open(os.path.join(ROOT, "assets", "disenos", "CANAS.json"))))


def _ensayo(bearing=0):
    d = _diseno()
    geo = dict(T.default_geo(d, LAT, LON), bearing=bearing, side=T.default_side(d, bearing))
    xy = lambda lat, lon: ((lon - LON) * KX, (lat - LAT) * T.M_LAT)          # noqa: E731
    shapes = [(sh, [xy(*p) for p in sh["poly"]]) for sh in T.footprint_geo(d, geo)]
    return d, geo, shapes, xy


def _esperadas(d, shapes, fila=0):
    """Zonas que se cruzan al caminar una hilera, en orden (lo igual y seguido es una sola)."""
    tr = Z.ZoneTracker(shapes, d)
    out = []
    for sh, _ in sorted((s for s in shapes if s[0]["row"] == fila), key=lambda s: s[0]["u0"]):
        k = tr.clave(sh)
        if not out or out[-1] != k:
            out.append(k)
    return out


def _caminata(d, geo, xy, tr, fila=0, desde=-6.0, hasta=None, vel=1.5, ruido=0.0, acc=3.5, seed=1):
    """Camina por el centro de una hilera, una lectura por segundo, y devuelve los avisos."""
    rnd = random.Random(seed)
    fin = hasta if hasta is not None else T.extent(d)[2] + 14
    avisos, t, u = [], 0.0, desde
    while u <= fin:
        lat, lon = T.to_latlon(geo, u, fila * d["row_gap"])
        x, y = xy(lat, lon)
        a = tr.actualizar(x + rnd.gauss(0, ruido), y + rnd.gauss(0, ruido), acc, ahora=t)
        if a:
            avisos.append(a)
        u, t = u + vel, t + 1.0
    return avisos


def _claves(avisos, tr):
    return [a["zona"] for a in avisos]


@pytest.mark.parametrize("bearing", [0, 180, 20])
def test_caminando_una_hilera_avisa_cada_cambio_de_parcela(bearing):
    d, geo, shapes, xy = _ensayo(bearing)
    tr = Z.ZoneTracker(shapes, d)
    avisos = _caminata(d, geo, xy, tr)
    esperadas = [tr.nombre((k, next(sh for sh, _ in shapes if tr.clave(sh) == k))) for k in _esperadas(d, shapes)]
    vistas = [a["zona"] for a in avisos if a["tipo"] != "fuera"]
    assert vistas == esperadas                           # ni se salta una parcela ni avisa dos veces
    assert avisos[0]["texto"].startswith("Entras al ensayo")
    assert avisos[-1]["tipo"] == "fuera" and sum(a["tipo"] == "fuera" for a in avisos) == 1
    assert {a["tipo"] for a in avisos} >= {"entra", "cambia", "borde", "fuera"}


def test_con_el_bailoteo_del_gps_no_avisa_de_mas():
    d, geo, shapes, xy = _ensayo(0)
    esperadas = len(_esperadas(d, shapes))
    for seed in range(8):
        tr = Z.ZoneTracker(shapes, d)
        avisos = _caminata(d, geo, xy, tr, ruido=1.2, vel=1.2, seed=seed)       # ±1,2 m, a paso lento
        dentro = [a for a in avisos if a["tipo"] != "fuera"]
        assert esperadas - 3 <= len(dentro) <= esperadas + 3, (seed, len(dentro), esperadas)
        assert not any(a["zona"] == b["zona"] for a, b in zip(avisos, avisos[1:]))      # nunca el mismo dos veces


def test_nombres_con_tratamiento_repeticion_y_testigo():
    d, geo, shapes, xy = _ensayo(0)
    d["treatments"][2]["name"] = "Testigo sin poda"
    tr = Z.ZoneTracker(shapes, d)
    sh = next(s for s, _ in shapes if s.get("code") == "T3")
    assert tr.nombre((tr.clave(sh), sh)).startswith("T3") and tr.nombre((tr.clave(sh), sh)).endswith("(testigo)")
    sh1 = next(s for s, _ in shapes if s.get("code") == "T1")
    assert "(testigo)" not in tr.nombre((tr.clave(sh1), sh1))
    assert tr.nombre(None) == "fuera del ensayo"
    borde = next(s for s, _ in shapes if s["kind"] == "borde")
    assert tr.nombre((tr.clave(borde), borde)) == "Borde"


def test_lecturas_malas_o_repetidas_no_avisan():
    d, geo, shapes, xy = _ensayo(0)
    tr = Z.ZoneTracker(shapes, d)
    sh, poly = next(s for s in shapes if s[0]["kind"] == "plot")
    x = sum(p[0] for p in poly) / len(poly)
    y = sum(p[1] for p in poly) / len(poly)
    for t in range(10):                                  # mala precisión: se ignoran
        assert tr.actualizar(x, y, Z.MAX_ACC + 5, ahora=t) is None
    nuevos = [tr.actualizar(x, y, 3, ahora=20 + t) for t in range(10)]
    assert sum(a is not None for a in nuevos) == 1       # una sola vez, aunque sigan llegando lecturas


def test_partir_afuera_no_avisa_y_volver_a_entrar_si():
    d, geo, shapes, xy = _ensayo(0)
    tr = Z.ZoneTracker(shapes, d)
    for t in range(6):
        assert tr.actualizar(5000, 5000, 3, ahora=t) is None       # lejos: no hay nada que avisar
    lat, lon = T.to_latlon(geo, 12, 0)
    x, y = xy(lat, lon)
    visto = [tr.actualizar(x, y, 3, ahora=10 + t) for t in range(3)]
    assert [a["tipo"] for a in visto if a] == ["entra"]


def test_avisos_demasiado_juntos_cambian_el_estado_pero_no_suenan():
    d, geo, shapes, xy = _ensayo(0)
    tr = Z.ZoneTracker(shapes, d)
    sh = [s for s, _ in shapes if s["kind"] == "plot" and s["row"] == 0]
    pts = []
    for s in sh[:3]:
        lat, lon = T.to_latlon(geo, (s["u0"] + s["u1"]) / 2, 0)
        pts.append(xy(lat, lon))
    seguidos = []
    for i, (x, y) in enumerate(pts):                     # tres parcelas en 6 s: el 2.º y 3.º no suenan
        for j in range(2):
            a = tr.actualizar(x, y, 3, ahora=i * 2 + j)
            if a:
                seguidos.append(a)
    assert len(seguidos) == 3 and not seguidos[0]["callar"] and seguidos[1]["callar"]


def test_patrones_y_preferencias(tmp_path):
    for tipo in ("entra", "cambia", "borde", "fuera"):
        tonos, vib = Z.PATRONES[tipo]
        assert tonos and vib[0] == 0 and len(vib) % 2 == 0
    a = Z.Alerts()
    assert a.fire("entra") is False and a.fire("no existe") is False         # fuera de Android: no hace nada
    import platform_utils
    platform_utils.reset_global_cache()
    assert Z.prefs() == {"on": True, "sound": True, "vibrate": True}
    Z.set_pref("sound", False)
    platform_utils.reset_global_cache()                  # como al cerrar y abrir la app
    assert Z.prefs() == {"on": True, "sound": False, "vibrate": True}
    assert not any(k.startswith("gps_") for k in platform_utils.GLOBAL_KEYS)      # solo en el teléfono


def test_cruzar_a_otra_repeticion_del_mismo_tratamiento_tambien_avisa():
    d, geo, shapes, xy = _ensayo(0)
    tr = Z.ZoneTracker(shapes, d)
    fila = sorted((s for s, _ in shapes if s["row"] == 0 and s["kind"] == "plot"), key=lambda s: s["u0"])
    par = next((a, b) for a, b in zip(fila, fila[1:]) if a["code"] == b["code"] and a["rep"] != b["rep"] and abs(a["u1"] - b["u0"]) < 1e-6)
    avisos = []
    for s in par:
        lat, lon = T.to_latlon(geo, (s["u0"] + s["u1"]) / 2, 0)
        x, y = xy(lat, lon)
        avisos += [a for a in (tr.actualizar(x, y, 3, ahora=len(avisos) * 10 + j) for j in range(2)) if a]
    assert [a["tipo"] for a in avisos] == ["entra", "cambia"] and "Rep." in avisos[1]["texto"]


def test_volver_a_dibujar_el_ensayo_no_avisa_de_nuevo():
    """Después de marcar se rearma el mapa: si se sigue en la misma parcela, no hay otro aviso, y al
    pasar a la siguiente dice de cuál se viene."""
    from ui import zone_alerts as Z
    d = {"treatments": [], "reps": []}
    shapes = [({"kind": "plot", "code": c, "rep": 0, "row": 0}, [(0, y), (2, y), (2, y + 20), (0, y + 20)])
              for c, y in (("T1", 0), ("T2", 20))]
    a = Z.ZoneTracker(shapes, d)
    assert [bool(a.actualizar(1, 8, 3, ahora=t)) for t in (10, 11)] == [False, True]
    b = Z.ZoneTracker(shapes, d)
    b.seguir(a)
    assert not any(b.actualizar(1, 9, 3, ahora=t) for t in (20, 21, 22))
    b.actualizar(1, 32, 3, ahora=30)
    assert b.actualizar(1, 33, 3, ahora=31)["texto"] == "Pasas de T1 a T2"
    nuevo = Z.ZoneTracker(shapes, d)
    nuevo.seguir(None)                       # otro ensayo: parte de cero
    assert nuevo.sin_dato
