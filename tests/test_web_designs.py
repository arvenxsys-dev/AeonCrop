"""Diseños en la web (web/designs.js): un guardado no pisa lo que el teléfono subió a Drive entretanto."""
import json
import os
import shutil
import subprocess

import pytest

NODE = shutil.which("node")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
pytestmark = pytest.mark.skipif(NODE is None, reason="sin Node.js")

BASE = {"uid": "abc", "name": "Ensayo", "place": "AM", "spacing": 0.35, "rows": [{"name": "Hilera 1", "items": []}],
        "updated": "2026-12-01T10:00:00.000"}
GPS = {"geo": {"lat": -39.8, "lon": -73.2, "bearing": 12.0, "side": 1, "pw": [[[0, 0, 0], [5, .2, .1], [9, 0, 0]]]},
       "gps": {"marks": [{"key": "0:head", "lat": -39.8, "lon": -73.2, "acc": .5, "n": 3}], "fit": {"rms": .3}},
       "field": None, "updated": "2026-12-30T09:00:00.000"}


def _run(tmp_path, cases):
    src, out = tmp_path / "in.json", tmp_path / "out.json"
    src.write_text(json.dumps({"cases": cases}), encoding="utf-8")
    subprocess.run([NODE, os.path.join(ROOT, "tests", "web_designs.mjs"), str(src), str(out)], check=True, cwd=ROOT)
    return json.loads(out.read_text(encoding="utf-8"))


def test_editar_otra_cosa_conserva_el_ajuste_gps_del_telefono(tmp_path):
    r, = _run(tmp_path, [{"base": BASE, "phone": GPS, "web": {"name": "Ensayo renombrado"}, "confirm": False}])
    assert r["drive"]["name"] == "Ensayo renombrado"                  # lo editado en la web sube…
    assert r["drive"]["geo"] == GPS["geo"] and r["drive"]["gps"] == GPS["gps"]     # …sin perder el ajuste
    assert r["local"]["geo"] == GPS["geo"] and r["drive"]["updated"] > GPS["updated"]


def test_sin_cambios_en_drive_se_guarda_como_siempre(tmp_path):
    r, = _run(tmp_path, [{"base": BASE, "phone": None, "web": {"name": "Otro", "geo": GPS["geo"]}, "confirm": False}])
    assert r["drive"]["name"] == "Otro" and r["drive"]["geo"] == GPS["geo"] and r["uploads"] == 1


@pytest.mark.parametrize("confirm", [False, True])
def test_si_los_dos_cambiaron_lo_mismo_se_avisa(tmp_path, confirm):
    """La web ubica a mano y el teléfono ajustó con GPS (o los dos cambiaron hileras): no se pisa."""
    web = {"geo": {"lat": -39.9, "lon": -73.3, "bearing": 200.0, "side": -1}}
    phone_rows = {"rows": [{"name": "Hilera 1", "items": [{"t": "plot", "code": "A", "holes": 10}]}], "updated": GPS["updated"]}
    for phone in (GPS, phone_rows):
        r, = _run(tmp_path, [{"base": BASE, "phone": phone, "web": web if phone is GPS else {"name": "X"}, "confirm": confirm}])
        assert r["uploads"] == 0 and r["drive"] == {**BASE, **phone}           # Drive queda como lo dejó el teléfono
        if confirm:                                                            # «cargar la versión nueva»
            assert r["result"] == "adopted" and all(r["local"].get(k) == v for k, v in phone.items())
        else:
            assert "cambió en otro equipo" in r["error"]


def test_guardado_automatico_no_pisa_ni_pregunta(tmp_path):
    """La ubicación automática por sector (trialmap) sobre datos viejos: queda la de Drive."""
    r, = _run(tmp_path, [{"base": BASE, "phone": GPS, "web": {"field": {"predio": "AM", "keys": ["1"], "auto": True}},
                          "confirm": True, "auto": True}])
    assert r["uploads"] == 0 and r["result"] == "adopted" and r["local"]["geo"] == GPS["geo"] and not r["local"].get("field")


def test_reemplazar_un_ajuste_gps_lo_guarda_y_lo_marca_como_la_app(tmp_path):
    """trialmap.js: releaseFit deja gps.before con los mismos campos que PLACEMENT (gps_fit) y
    gps.fit_off, así la app no lo cree ajustado ni lo reajusta sola (pending_fit)."""
    import gps_fit
    placement = list(gps_fit.PLACEMENT)
    src = open(os.path.join(ROOT, "web", "trialmap.js"), encoding="utf-8").read()
    fns = src[src.index("export const PLACEMENT"):src.index("// ------------------------------------------------------------------ geometría")]
    d = {"name": "E", "rows": [{"name": "Hilera 1"}], "geo": {"lat": -39.8, "lon": -73.2, "bearing": 10, "pw": [[[0, 0, 0]]]},
         "row_gap": 3.1, "gps": {"marks": [{"key": "0:head", "lat": -39.8, "lon": -73.2, "acc": .5, "n": 2}], "fit": {"rms": .3}}}
    js = tmp_path / "f.mjs"
    js.write_text(fns.replace("export ", "") + f"""
const d = {json.dumps(d)}, sinGps = {{ name: "S", geo: {{ lat: 1 }} }};
const out = {{ placement: PLACEMENT, fitted: isFitted(d), released: releaseFit(d), again: releaseFit(d), d, otro: releaseFit(sinGps), sinGps }};
console.log(JSON.stringify(out));""")
    out = json.loads(subprocess.run([NODE, str(js)], capture_output=True, text=True, check=True).stdout)
    assert out["placement"] == placement
    assert out["fitted"] and out["released"] and not out["again"] and not out["otro"]
    g = out["d"]["gps"]
    assert g["before"] == {"geo": d["geo"], "row_gap": d["row_gap"]} and g["fit_off"] is True and "fit" not in g
    assert g["marks"] == d["gps"]["marks"] and out["d"]["geo"] == d["geo"]      # nada más cambia aquí
    assert out["sinGps"] == {"name": "S", "geo": {"lat": 1}}
    # la app: no lo da por ajustado ni pendiente de ajustar
    import gps_fit as G
    pending = bool(out["d"].get("rows") and G.marks(out["d"]) and not g.get("fit") and not g.get("fit_off"))
    assert not pending and not g.get("fit")


def test_cambiar_hileras_lleva_las_marcas_gps(tmp_path):
    """designs.js: mover, agregar, duplicar o quitar hileras manda a gps_fit.fit_json («hileras») de
    dónde viene cada una (orden), con los ejemplos de Datos; las marcas siguen a su hilera."""
    import gps_fit as G
    import trial_design as T
    src = open(os.path.join(ROOT, "web", "designs.js"), encoding="utf-8").read()
    assert src.count("d.rows.splice(") == 0 and src.count("cur.rows.splice(") == 0     # todo pasa por editRows
    for call in ("ROW_OPS.move(from, i)", "ROW_OPS.insert(d.rows.length", "ROW_OPS.insert(i, row)", "ROW_OPS.swap(a, j)",
                 "ROW_OPS.dup(a, r)", "ROW_OPS.del(a)", '"hileras", JSON.stringify({ orden, rows })'):
        assert call in src, call
    casos = [["move", [3, 0]], ["dup", [1, "C"]], ["insert", [4, "N"]], ["swap", [0, 1]], ["del", [2]]]
    js = tmp_path / "o.mjs"
    js.write_text("""globalThis.window = {}; globalThis.document = { getElementById: () => ({}) };
const DS = await import(%s);
const out = %s.map(([op, args]) => { const rows = ["A", "B", "C", "D"], orden = [0, 1, 2, 3];
  DS.ROW_OPS[op](...args)(rows, orden); return { rows, orden }; });
console.log(JSON.stringify(out));""" % (json.dumps("file://" + os.path.join(ROOT, "web", "designs.js")), json.dumps(casos)))
    out = json.loads(subprocess.run([NODE, str(js)], capture_output=True, text=True, check=True).stdout)
    assert [o["orden"] for o in out] == [[3, 0, 1, 2], [0, 1, 1, 2, 3], [0, 1, 2, 3, None], [1, 0, 2, 3], [0, 1, 3]]
    assert [o["rows"] for o in out][:3] == [["D", "A", "B", "C"], ["A", "B", "C", "C", "D"], ["A", "B", "C", "D", "N"]]
    d = T.new_design("Con marcas", rows=4)
    for i, r in enumerate(d["rows"]):
        r["items"] = [{"t": "plot", "code": "A", "rep": 0, "holes": 40 + i, "plants": 40}]
    d["treatments"] = [{"code": "A"}]
    d = T.normalize(d)
    for i in range(4):
        G.set_mark(d, f"{i}:head", {"lat": -39 - i / 1e4, "lon": -73.0, "acc": .5, "n": 3})
    r = json.loads(G.fit_json(json.dumps(d), "hileras", json.dumps({"orden": out[0]["orden"],
                                                                     "rows": [d["rows"][k] for k in out[0]["orden"]]})))
    assert r["ok"] and [m["lat"] for m in G.marks(r["design"]).values()] == [-39 - k / 1e4 for k in out[0]["orden"]]
    # sin marcas también pasa por «hileras»: corrige field.keys, shifts y sizes
    f = dict(d, gps=None, field={"predio": "AM", "keys": ["a", "b", "c", "d"], "head": "N", "shifts": {"0": 1.5}})
    r = json.loads(G.fit_json(json.dumps(f), "hileras", json.dumps({"orden": out[2]["orden"], "rows": f["rows"] + [{"name": "N", "items": []}]})))
    assert r["ok"] and r["design"]["field"]["keys"] == ["a", "b", "c", "d", None] and r["design"]["field"]["shifts"] == {"0": 1.5}


def test_hileras_reales_se_guardan_igual_que_en_la_app(tmp_path):
    """setGpsRows (trialmap.js) = field_link.set_gps_rows, también en un ensayo ubicado a mano, sin «gps»."""
    import shutil
    import field_link
    if not shutil.which("node"):
        pytest.skip("sin Node.js")
    src = open(os.path.join(ROOT, "web", "trialmap.js"), encoding="utf-8").read()
    i = src.index("export function setGpsRows")
    fn = src[i:src.index("\n}\n", i) + 3].replace("export ", "")
    base = [{}, {"gps": {"marks": [{"key": "0:head"}]}}, {"gps": {"rows": {"predio": "X", "keys": ["a", "b"]}}}]
    casos = [(d, k) for d in base for k in (["k1", None], [None, None])]
    js = tmp_path / "r.mjs"
    js.write_text(fn + f"const c = {json.dumps(casos)}; for (const [d, k] of c) setGpsRows(d, 'AM', k); console.log(JSON.stringify(c.map((x) => x[0])));")
    web = json.loads(subprocess.run(["node", str(js)], capture_output=True, text=True, check=True).stdout)
    app = []
    for d, k in casos:
        d = dict(json.loads(json.dumps(d)), rows=[{}, {}])
        field_link.set_gps_rows(d, "AM", k)
        d.pop("rows")
        app.append(d)
    assert web == app
