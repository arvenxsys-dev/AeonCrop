import json
import math
import random

import pytest

import gps_fit as G
import trial_design as T


def _design():
    d = json.load(open("assets/disenos/CANAS.json"))
    return T.normalize(d)


def _truth(d):
    return {"lat": -36.5, "lon": -72.1, "bearing": 7.5, "side": 1, "k": 1.03}


def _mark(d, geo, key, gap, noise=0.0, rnd=None):
    t = {x["key"]: x for x in G.targets(d)}[key]
    dd = dict(d, row_gap=gap)
    lat, lon = T.to_latlon(geo, t["u"], t["row"] * gap)
    if noise:
        lat += rnd.gauss(0, noise) / G.M_LAT
        lon += rnd.gauss(0, noise) / (G.M_LAT * math.cos(math.radians(lat)))
    return {"key": key, "lat": lat, "lon": lon, "acc": max(noise, .05), "n": 30}


def test_average_rejects_jumps_and_is_honest():
    rnd = random.Random(1)
    lat, lon = -36.5, -72.1
    fx = []
    for i in range(60):
        e, n = rnd.gauss(0, 1.5), rnd.gauss(0, 1.5)
        fx.append((lat + n / G.M_LAT, lon + e / (G.M_LAT * math.cos(math.radians(lat))), 3.5, i * .5))
    fx.append((lat + 40 / G.M_LAT, lon, 3.5, 30))           # un salto del GPS
    a = G.average(fx)
    assert a["dropped"] >= 1
    assert G.distance_m(a["lat"], a["lon"], lat, lon) < 1.0
    assert .3 < a["acc"] < 2.0                                  # 30 s: no promete centímetros


def test_fit_recovers_position_bearing_length_and_gap():
    d = _design()
    geo = _truth(d)
    ms = {k: _mark(d, geo, k, 2.9) for k in ("0:head", "0:tail", "3:head", "3:tail")}
    r = G.fit(d, ms)
    assert r["rms"] < .01
    assert abs(r["geo"]["bearing"] - 7.5) < .01
    assert abs(r["geo"]["k"] - 1.03) < 1e-3
    assert abs(r["row_gap"] - 2.9) < 1e-3
    assert r["geo"]["side"] == 1
    assert G.distance_m(r["geo"]["lat"], r["geo"]["lon"], geo["lat"], geo["lon"]) < .01


def test_fit_with_noise_and_apply_roundtrip():
    rnd = random.Random(3)
    d = _design()
    geo = dict(_truth(d), side=-1, bearing=183.0)
    ms = {t["key"]: _mark(d, geo, t["key"], 3.0, .5, rnd) for t in G.targets(d)}
    r = G.fit(d, ms)
    assert r["geo"]["side"] == -1 and abs(r["geo"]["bearing"] - 183) < 1
    assert r["rms"] < 1.0
    G.apply(d, r)
    d2 = T.normalize(json.loads(json.dumps(d)))
    assert d2["geo"]["k"] == r["geo"]["k"] and "field" not in d2
    p = G.predicted(d2, "2:tail")
    t = {x["key"]: x for x in G.targets(d)}["2:tail"]
    real = T.to_latlon(geo, t["u"], 2 * 3.0)
    assert G.distance_m(*p, *real) < 1.0


def test_one_mark_only_moves_and_marks_edit():
    d = _design()
    d["geo"] = {"lat": -36.5, "lon": -72.1, "bearing": 0, "side": 1}
    G.set_mark(d, "0:head", {"lat": -36.5001, "lon": -72.1, "acc": 1.2, "n": 20})
    r = G.fit(d)
    assert r["solved"] == ["posición"] and r["geo"]["bearing"] == 0
    G.nudge(d, "0:head", 0, 1.0)
    m = G.marks(d)["0:head"]
    assert m["edited"] and abs((m["lat"] + 36.5001) * G.M_LAT - 1.0) < 1e-6
    G.set_mark(d, "0:head", None)
    assert G.marks(d) == {}


# ---------------------------------------------------------------- lecturas del teléfono (geo.py)
class _Loc:
    def __init__(self, prov, acc, lat=-36.5, lon=-72.1):
        self.prov, self.acc, self.lat, self.lon = prov, acc, lat, lon

    def hasAccuracy(self): return True          # noqa: E704, N802
    def getAccuracy(self): return self.acc      # noqa: E704, N802
    def getLatitude(self): return self.lat      # noqa: E704, N802
    def getLongitude(self): return self.lon     # noqa: E704, N802
    def getProvider(self): return self.prov     # noqa: E704, N802


def test_stream_shows_rough_position_until_satellites_arrive(monkeypatch):
    import geo
    clock = [100.0]
    monkeypatch.setattr(geo.time, "monotonic", lambda: clock[0])
    got = []
    st = geo.LocationStream(lambda la, lo, acc, t: got.append((acc, st.rough)), lambda m: None,
                            schedule=lambda fn: fn())
    st._offer(_Loc("network", 35))              # bajo techo: antes se botaba y no se veía nada
    st._offer(_Loc("fused", 9))
    assert got == [(35, True), (9, False)]
    st._offer(_Loc("gps", 4))
    clock[0] += 1
    st._offer(_Loc("network", 30))              # con satélites, lo demás se ignora
    assert got[2:] == [(4, False)]
    clock[0] += 10                              # se perdieron los satélites
    st._offer(_Loc("network", 30))
    assert got[3:] == [(30, True)]
    st.stop()
    st._offer(_Loc("gps", 3))
    assert len(got) == 4


def test_permission_asks_for_precise_and_answers_in_kivy_thread(monkeypatch):
    """Con solo «Aproximada» se vuelve a pedir, y la respuesta (de otro hilo) pasa por el reloj."""
    import sys
    import types

    import geo
    fine, coarse = geo.LOCATION_PERMISSIONS
    have, asked, queue, got = {coarse}, [], [], []
    mod = types.ModuleType("android.permissions")
    mod.check_permission = lambda p: p in have
    mod.request_permissions = lambda ps, cb: (asked.append(ps), cb(ps, [False, True]))
    monkeypatch.setitem(sys.modules, "android", types.ModuleType("android"))
    monkeypatch.setitem(sys.modules, "android.permissions", mod)
    monkeypatch.setattr(geo, "IS_ANDROID", True)
    monkeypatch.setattr(geo.LocationRequest, "_kivy_schedule", staticmethod(queue.append))
    geo.request_location_permission(got.append)
    assert asked == [[fine, coarse]] and not got
    queue.pop()()
    assert got == [True]                        # aproximada: igual sirve, la pantalla lo avisa
    have.add(fine)
    geo.request_location_permission(got.append)
    assert got == [True, True] and len(asked) == 1


def test_plan_geometry_is_shared_between_maps():
    """Triangular los sectores es lento: una sola vez por plano, el mismo para todos los mapas."""
    import pytest
    pytest.importorskip("kivy")
    from ui.sector_map import geometry, load_map
    plan = load_map("AM")
    parts, labels, bbox = geometry(plan)
    assert geometry(plan)[0] is parts
    assert set(labels) == set(bbox) == {s["id"] for s in plan["sectors"]}


# ---------------------------------------------------------------- cada hilera a sus marcas
def _at(p, de=0.0, dn=0.0, acc=1.5):
    return {"lat": p[0] + dn / G.M_LAT, "lon": p[1] + de / (G.M_LAT * math.cos(math.radians(p[0]))), "acc": acc}


def _placed(**kw):
    return T.normalize(dict(_design(), geo=dict(_truth(_design()), **kw), field=None))


def _fitted(d, r):
    d = json.loads(json.dumps(dict(d)))
    G.apply(d, r)
    return T.normalize(d)


def test_only_ends_marked_stretches_rows_and_keeps_starts():
    d = _placed()
    now = G.current_ends(d)
    n = len(d["rows"])
    # los finales quedaron a 6 m (primera) y 2 m (última) más allá, siguiendo la hilera
    b = math.radians(7.5)
    far = lambda p, m: _at(p, m * math.sin(b), m * math.cos(b))     # noqa: E731
    ms = {"0:tail": far(now["0:tail"], 6), f"{n - 1}:tail": far(now[f"{n - 1}:tail"], -2)}
    r = G.fit_rows(d, ms)
    new = G.current_ends(_fitted(d, r))
    for k, m in ms.items():
        assert G.distance_m(*new[k], m["lat"], m["lon"]) < .02
    for i in range(n):
        assert G.distance_m(*new[f"{i}:head"], *now[f"{i}:head"]) < .02     # los inicios no se mueven
    # la hilera 1 (sin marcar) sigue a sus vecinas: entre +6 y -2
    grow = G.distance_m(*new["1:head"], *new["1:tail"]) - G.distance_m(*now["1:head"], *now["1:tail"])
    assert abs(grow - (6 - 8 / (n - 1))) < .1


def test_each_row_hits_its_marks_and_plots_keep_proportions():
    d = _placed()
    now = G.current_ends(d)
    rnd = random.Random(5)
    ms = {k: _at(p, rnd.uniform(-4, 4), rnd.uniform(-4, 4)) for k, p in now.items()}
    d2 = _fitted(d, G.fit_rows(d, ms))
    new = G.current_ends(d2)
    assert max(G.distance_m(*new[k], m["lat"], m["lon"]) for k, m in ms.items()) < .02
    for i in range(len(d["rows"])):
        ratio = {round(G.distance_m(*sh["poly"][0], *sh["poly"][1]) / (sh["u1"] - sh["u0"]), 3)
                 for sh in T.footprint_geo(d2) if sh["row"] == i and sh["u1"] - sh["u0"] > 1}
        assert max(ratio) - min(ratio) < .012                    # la misma escala en toda la hilera


def test_unplaced_trial_wrong_mark_and_field_rows():
    d = T.normalize(dict(_design(), geo=None, field=None))
    truth = G.current_ends(_placed())
    r = G.fit_rows(d, {k: _at(truth[k]) for k in ("0:tail", "2:tail")})
    assert "rows" not in r                                        # sin inicios conocidos: parejo
    ms = {k: _at(truth[k]) for k in ("0:head", "0:tail", "3:head", "3:tail")}
    assert "rows" in G.fit_rows(d, ms)
    # la marca del final tomada en el inicio: no aplasta la hilera, avisa
    p = _placed()
    bad = G.fit_rows(p, {"0:tail": _at(truth["0:head"])})
    assert "warn" in bad and "adj" not in bad["geo"]
    # ensayo sobre las hileras del plano (sin geo): parte de donde está dibujado
    r = G.fit_rows(d, {"1:tail": _at(truth["1:tail"], 0, 3)}, ends=truth)
    new = G.current_ends(_fitted(d, r))
    assert G.distance_m(*new["0:head"], *truth["0:head"]) < .02
    assert abs((new["1:tail"][0] - truth["1:tail"][0]) * G.M_LAT - 3) < .02


def test_row_adjust_dropped_if_rows_change_and_same_in_web(tmp_path):
    import shutil
    import subprocess
    d = _placed()
    now = G.current_ends(d)
    d = _fitted(d, G.fit_rows(d, {"0:tail": _at(now["0:tail"], 2, 5)}))
    assert len(d["geo"]["adj"]) == len(d["rows"])
    assert "adj" not in T.normalize(dict(d, rows=d["rows"][:-1]))["geo"]
    if not shutil.which("node"):
        return
    src = open("web/trialmap.js", encoding="utf-8").read()
    fns = src[src.index("export function offset"):src.index("function centered")].replace("export ", "")
    js = tmp_path / "t.mjs"
    js.write_text("const M_LAT = 111320;\n" + fns + "const g = " + json.dumps(d["geo"])
                  + ";\nconsole.log(JSON.stringify([[0,0,0],[0,40,1],[2,33,6]].map(([r,u,v]) => toLatLon(g, ...warp(g, r, u, v)))));")
    out = json.loads(subprocess.run(["node", str(js)], capture_output=True, text=True, check=True).stdout)
    for (r, u, v), q in zip(((0, 0, 0), (0, 40, 1), (2, 33, 6)), out):
        assert G.distance_m(*T.to_latlon(d["geo"], *T.warp(d["geo"], r, u, v)), *q) < 1e-6


def test_whole_trial_with_one_end_only_moves_without_turning():
    d = _placed()
    now = G.current_ends(d)
    ms = {"0:tail": _at(now["0:tail"], 0, 6), "3:tail": _at(now["3:tail"], 0, -6)}      # pie en diagonal
    r = G.fit(d, ms, move_only=True)
    assert r["solved"] == ["posición"] and r["row_gap"] == d["row_gap"]
    assert abs(r["geo"]["bearing"] - 7.5) < 1e-6 and r["geo"]["k"] == d["geo"]["k"]


def test_lado_de_las_hileras_igual_en_la_web(tmp_path):
    """web/trialmap.js decide el lado como trial_design.default_side, en todos los rumbos."""
    import math
    import shutil
    import subprocess
    if not shutil.which("node"):
        pytest.skip("sin Node.js")
    src = open("web/trialmap.js", encoding="utf-8").read()
    fn = src[src.index("export const EW_TOLERANCE"):src.index("export function offset")].replace("export ", "")
    rumbos = [i / 4 for i in range(360 * 4)] + [84.9, 85.1, 94.9, 95.1, 264.9, 265.1, 274.9, 275.1]
    geos = [{"bearing": b, "side": s} for b in (0, 60, 85.5, 90, 180, 240, 270) for s in (1, -1)] + [{"side": -1}, None]
    js = tmp_path / "s.mjs"
    js.write_text(fn + f"console.log(JSON.stringify([{json.dumps(rumbos)}.map(defaultSide), "
                  f"{json.dumps(geos)}.map(sideReversed), EW_TOLERANCE]));")
    out, rev, tol = json.loads(subprocess.run(["node", str(js)], capture_output=True, text=True, check=True).stdout)
    assert out == [T.default_side({}, b) for b in rumbos] and rev == [T.side_reversed(g) for g in geos]
    assert tol == T.EW_TOLERANCE
    for b, s in zip(rumbos, out):                    # la Hilera 1 al oeste: la siguiente queda más al este
        east = math.cos(math.radians(b)) * s
        assert east > 0 or (abs(math.cos(math.radians(b))) < math.sin(math.radians(T.EW_TOLERANCE)) and -math.sin(math.radians(b)) * s > 0), b


def test_fit_avisa_si_la_hilera_1_queda_al_este():
    """Las marcas mandan (son mediciones): el lado no se cambia, solo se avisa."""
    import trial_design as T
    d = T.new_design("Al revés", rows=4)
    for r in d["rows"]:
        r["items"] = [{"t": "plot", "code": "A", "rep": 0, "holes": 40, "plants": 40}]
    d["treatments"] = [{"code": "A"}]
    for side, aviso in ((1, False), (-1, True)):
        geo = {"lat": -39.8, "lon": -73.2, "bearing": 10.0, "side": side}
        ms = {t["key"]: dict(zip(("lat", "lon"), T.to_latlon(geo, t["u"], t["v"])), acc=.5)
              for t in G.targets(d)}
        res = G.fit(d, ms)
        assert res["geo"]["side"] == side and res["al_reves"] is aviso
