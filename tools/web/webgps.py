"""
tools/web/webgps.py
===================
Marcas GPS de un ensayo en la web (con Pyodide): la web no repite la lógica, la toma de gps_fit.py.

    describe(d_json) -> {marks: [{key, lat, lon, acc, n, edited, row, label}], fitted, rms, can_restore}
    restore(d_json)  -> el diseño de vuelta a como estaba antes del ajuste (gps_fit.restore)

Va en py.zip (tools/make_web_data.py).
"""
import json

import gps_fit as G


def _can_restore(d: dict) -> bool:
    f = getattr(G, "can_restore", None)
    return bool(f and f(d))


def describe(d_json: str) -> str:
    d = json.loads(d_json)
    try:
        names = G._target_map(d, plots=True)
    except Exception:          # diseño a medias: las marcas se listan igual, con su clave
        names = {}
    out = []
    for key, m in G.marks(d).items():
        t = names.get(key) or {}
        row = int(key.split(":")[0]) if key.split(":")[0].isdigit() else None
        out.append({"key": key, "lat": m.get("lat"), "lon": m.get("lon"), "acc": m.get("acc"), "n": m.get("n"),
                    "edited": bool(m.get("edited")), "row": row, "label": t.get("label") or key})
    g = d.get("gps") or {}
    fit = g.get("fit") or {}
    return json.dumps({"marks": out, "fitted": bool(fit), "rms": fit.get("rms"), "can_restore": _can_restore(d)},
                      ensure_ascii=False)


def restore(d_json: str) -> str:
    """Error si no se puede (sin ajuste o sin la ubicación de antes)."""
    d = json.loads(d_json)
    if not hasattr(G, "restore"):
        raise ValueError("Esta versión todavía no sabe volver: hágalo en el teléfono.")
    if not G.restore(d):
        raise ValueError("No hay una ubicación anterior guardada para volver.")
    return json.dumps(d, ensure_ascii=False)
