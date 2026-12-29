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


# ------------------------------------------------------------------ marcas de parcelas
def _plots_design():
    """3 hileras de 4 parcelas: A y B seguidas, un vacío, C cortada por un drenaje y D."""
    d = T.new_design("Tramos", rows=3)
    for r in d["rows"]:
        r["items"] = [{"t": "plot", "code": "A", "rep": 0, "holes": 40, "plants": 40},
                      {"t": "plot", "code": "B", "rep": 0, "holes": 30, "plants": 30},
                      {"t": "gap", "kind": "vacio", "holes": 6},
                      {"t": "plot", "code": "C", "rep": 0, "holes": 20, "plants": 20},
                      {"t": "drain", "m": 2.0},
                      {"t": "plot", "code": "C", "rep": 0, "holes": 20, "plants": 20},
                      {"t": "plot", "code": "D", "rep": 0, "holes": 34, "plants": 34}]
    d["treatments"] = [{"code": c} for c in "ABCD"]
    return T.normalize(d)


def _walk(d, truth, stretch, noise=0.0, seed=1, only=None, acc=None):
    """Marcas de una caminata: el terreno real estira cada tramo según `stretch` [(u_diseño, u_real)]."""
    rnd = random.Random(seed)
    out = {}
    for t in G.targets(d, plots=True):
        if only and not only(t):
            continue
        u = _interp(stretch, t["u"])
        lat, lon = T.to_latlon(truth, u, t["v"])
        if noise:
            lat += rnd.gauss(0, noise) / G.M_LAT
            lon += rnd.gauss(0, noise) / (G.M_LAT * math.cos(math.radians(lat)))
        out[t["key"]] = {"key": t["key"], "lat": lat, "lon": lon, "acc": acc or max(noise, .05), "n": 30}
    return out


def _interp(pts, u):
    for (a, ra), (b, rb) in zip(pts, pts[1:]):
        if a <= u <= b:
            return ra + (rb - ra) * (u - a) / (b - a)
    return u


def _real_err(d, geo, truth, stretch):
    """Error (m) de los límites de parcela dibujados respecto del terreno."""
    errs = []
    for t in G.targets(d, plots=True):
        p = T.to_latlon(geo, *T.warp(geo, t["row"], t["u"], t["v"]))
        q = T.to_latlon(truth, _interp(stretch, t["u"]), t["v"])
        errs.append(G.distance_m(*p, *q))
    return max(errs)


TRUTH = {"lat": -39.8, "lon": -73.2, "bearing": 32.0, "side": 1}


def _stretch(d):
    L = T.row_length(d["rows"][0], d["spacing"])
    # A mide 2 m más que en el diseño, B 1,5 m menos; el resto, igual
    return [(0, 0), (14, 16), (24.5, 25), (L, L + .5)]


def test_targets_de_parcelas_comparten_puntos():
    d = _plots_design()
    assert [t["key"] for t in G.targets(d)] == [f"{i}:{e}" for i in range(3) for e in ("head", "tail")]
    row0 = [t for t in G.targets(d, plots=True) if t["row"] == 0]
    # inicio de A = inicio de la hilera; fin de A = inicio de B; C cortada por el drenaje es una sola
    assert [t["key"] for t in row0] == ["0:head", "0:p:B|0#0:a", "0:p:B|0#0:b", "0:p:C|0#0:a",
                                        "0:p:D|0#0:a", "0:tail"]
    assert row0[0]["also"] == ["0:p:A|0#0:a"] and row0[1]["also"] == ["0:p:A|0#0:b"]
    assert row0[4]["also"] == ["0:p:C|0#0:b"] and row0[5]["also"] == ["0:p:D|0#0:b"]
    assert [round(t["u"], 2) for t in row0] == [0, 14, 24.5, 26.6, 42.6, 54.5]
    assert row0[1]["label"] == "Fin de A · Rep. I / inicio de B · Rep. I · Hilera 1"
    assert row0[3]["label"] == "Inicio de C · Rep. I · Hilera 1"


def test_sin_marcas_internas_el_resultado_es_el_de_hoy():
    d = dict(_plots_design(), geo=dict(TRUTH))
    ends = _walk(d, TRUTH, _stretch(d), only=lambda t: t["end"] != "plot")
    r = G.fit_rows(d, ends)
    assert "pw" not in r["geo"] and "marks_warn" not in r
    d2 = dict(d, geo=r["geo"])
    assert T.footprint_geo(d2) == T.footprint_geo(dict(d2, geo=dict(r["geo"], pw=[])))


@pytest.mark.parametrize("noise,tol", [(0.0, .02), (.3, 1.0)])
def test_caminata_estira_cada_tramo(noise, tol):
    d = dict(_plots_design(), geo=dict(TRUTH))
    st = _stretch(d)
    todas = _walk(d, TRUTH, st, noise=noise, seed=4)
    solo_ext = {k: m for k, m in todas.items() if ":p:" not in k}
    sin = G.fit_rows(d, solo_ext)
    con = G.fit_rows(d, todas)
    assert "largo de cada tramo" in con["solved"] and "marks_warn" not in con
    e_sin, e_con = _real_err(d, sin["geo"], TRUTH, st), _real_err(d, con["geo"], TRUTH, st)
    assert e_sin > 1.2 and e_con < tol and e_con < e_sin
    # el diseño no cambia: largos, hoyos, plantas, tratamientos
    d2 = dict(d)
    G.apply(d2, con)
    assert d2["rows"] == d["rows"] and d2["treatments"] == d["treatments"]
    assert T.totals(d2) == T.totals(d)


def test_marcas_parciales_y_de_poca_precision():
    d = dict(_plots_design(), geo=dict(TRUTH))
    st = _stretch(d)
    # solo la hilera 1 tiene marcas de parcela; ensayo ya ubicado, sin marcas de los extremos
    parcial = _walk(d, TRUTH, st, only=lambda t: t["row"] == 1 and t["end"] == "plot")
    r = G.fit_rows(d, parcial)
    assert r["geo"]["pw"][1] and not r["geo"]["pw"][0] and not r["geo"]["pw"][2]
    # una marca de teléfono (±4 m) tira menos que una de RTK
    one = {k: m for k, m in parcial.items() if k == "1:p:B|1#0:a"}
    corr = lambda acc: G.fit_rows(d, {k: dict(m, acc=acc) for k, m in one.items()})["geo"]["pw"][1][1][1]  # noqa
    assert 0 < corr(4) < corr(.05) and abs(corr(.05) - 2.0) < .05


def test_marcas_en_desorden_o_de_otra_hilera_no_se_usan():
    d = dict(_plots_design(), geo=dict(TRUTH))
    st = _stretch(d)
    ms = _walk(d, TRUTH, st, only=lambda t: t["row"] == 0)
    ms["0:p:B|0#0:b"], ms["0:p:B|0#0:a"] = (dict(ms["0:p:B|0#0:a"], key="0:p:B|0#0:b"),
                                           dict(ms["0:p:B|0#0:b"], key="0:p:B|0#0:a"))   # cambiadas
    r = G.fit_rows(d, ms)
    w = {x["key"] for x in r["marks_warn"]}
    assert w == {"0:p:B|0#0:a", "0:p:B|0#0:b"}                  # las dos cambiadas, ninguna se usa
    assert [k[0] for k in r["geo"]["pw"][0]] == [0, 26.6, 42.6, 54.5]   # las demás, sí
    used = [k[0] for k in r["geo"]["pw"][0]]
    assert used == sorted(used)                                  # nunca cruza ni invierte tramos
    pos = [T.warp(r["geo"], 0, u, 0)[0] for u in used]
    assert pos == sorted(pos)
    # marca tomada en la hilera vecina (3 m al lado)
    ms2 = _walk(d, TRUTH, st, only=lambda t: t["key"] == "0:p:C|0#0:a")
    m = ms2["0:p:C|0#0:a"]
    lat, lon = T.to_latlon(TRUTH, _interp(st, 26.6), 2 * d["row_gap"])
    r2 = G.fit_rows(d, {"0:p:C|0#0:a": dict(m, lat=lat, lon=lon, acc=.5)})
    assert "otra hilera" in r2["marks_warn"][0]["text"] and "pw" not in r2["geo"]
    # un tramo de 10,5 m llevado a 30 m con buena precisión: no se cree
    far = T.to_latlon(TRUTH, 44, 0)
    r3 = G.fit_rows(d, {"0:p:B|0#0:b": {"key": "0:p:B|0#0:b", "lat": far[0], "lon": far[1], "acc": .2}})
    assert "precisión" in r3["marks_warn"][0]["text"] or "vuelta" in r3["marks_warn"][0]["text"]


def test_version_anterior_y_sincronizacion(tmp_path):
    """Una versión anterior descarta geo["pw"] al guardar; las marcas quedan y se recalcula."""
    from tests.test_trial_design import FakeDrive
    d = dict(_plots_design(), geo=dict(TRUTH))
    ms = _walk(d, TRUTH, _stretch(d), noise=.2, seed=9)
    for k, m in ms.items():
        G.set_mark(d, k, m)
    r = G.fit_rows(d, G.marks(d))
    G.apply(d, r)
    d = T.normalize(d)
    assert d["geo"]["pw"] == r["geo"]["pw"]
    dibujo = T.footprint_geo(d)
    vieja = dict(d, geo={k: v for k, v in d["geo"].items() if k != "pw"})   # lo que guarda la anterior
    assert set(G.marks(vieja)) == set(ms)
    assert T.footprint_geo(vieja) == dibujo                                 # se recalcula al dibujar
    assert json.loads(T.footprint_json(json.dumps(vieja)))["geo"]["pw"] == r["geo"]["pw"]
    assert G.refresh(vieja) and vieja["geo"]["pw"] == r["geo"]["pw"] and not G.refresh(vieja)
    drive = FakeDrive()
    a, b = T.DesignStore(str(tmp_path / "a")), T.DesignStore(str(tmp_path / "b"))
    a.save(d)
    a.sync(drive)
    b.sync(drive)
    llegó = b.get(d["uid"])
    assert G.marks(llegó) == G.marks(d) and llegó["geo"]["pw"] == d["geo"]["pw"]
    assert T.footprint_geo(llegó) == dibujo
    # filas cambiadas: el ajuste por tramos ya no calza y se descarta, como adj
    assert "pw" not in T.normalize(dict(d, rows=d["rows"][:-1]))["geo"]


# ------------------------------------------------------------------ marca en movimiento
def _gps(rnd, n, acc=3.0):
    """Error del GPS de teléfono: un desvío que cambia lento (~2 m) más ruido de cada lectura."""
    be = bn = 0.0
    out = []
    for _ in range(n):
        be = .9 * be + rnd.gauss(0, .8)
        bn = .9 * bn + rnd.gauss(0, .8)
        out.append((be + rnd.gauss(0, .8), bn + rnd.gauss(0, .8), acc + rnd.uniform(-.5, .5)))
    return out


def _track(speed, sense, rnd, ts, bearing=25.0):
    """Lecturas de un recorrido a `speed` m/s por la hilera (sense +1 o -1); el toque en t = 0."""
    lat0, lon0 = -39.8, -73.2
    kx = G.M_LAT * math.cos(math.radians(lat0))
    b = math.radians(bearing)
    noise = _gps(rnd, len(ts))
    fx = []
    for t, (ne, nn, acc) in zip(ts, noise):
        s = sense * speed * t
        e, n = s * math.sin(b) + ne, s * math.cos(b) + nn
        fx.append((lat0 + n / G.M_LAT, lon0 + e / kx, acc, 1000 + t))
    return fx, (lat0, lon0), noise


@pytest.mark.parametrize("speed", [.5, 1.4, 3.0, 8.0])
@pytest.mark.parametrize("sense", [1, -1])
@pytest.mark.parametrize("ventana", ["antes", "alrededor"])
def test_marca_en_movimiento(speed, sense, ventana):
    ts = [i * 1.0 for i in range(-6, 1)] if ventana == "antes" else [i * 1.0 for i in range(-4, 4)]
    err_mov, err_prom, honesto, n = [], [], 0, 60
    for seed in range(n):
        rnd = random.Random(seed * 7 + int(speed * 10) + sense)
        fx, real, noise = _track(speed, sense, rnd, ts)
        m = G.average_moving(fx, 1000)
        a = G.average(fx)
        e = G.distance_m(m["lat"], m["lon"], *real)
        err_mov.append(e)
        err_prom.append(G.distance_m(a["lat"], a["lon"], *real))
        honesto += e <= 2.5 * m["acc"]
        assert abs(m["speed"] - speed) < 2.0
        # nunca más preciso que una marca quieta con el mismo GPS
        quieto = G.average([(real[0] + nn / G.M_LAT, real[1] + ne / (G.M_LAT * math.cos(math.radians(real[0]))),
                             acc, 1000 + t) for t, (ne, nn, acc) in zip(ts, noise)])
        assert m["acc"] >= quieto["acc"] - 1e-9
    media = lambda xs: sum(xs) / len(xs)  # noqa: E731
    assert honesto >= .85 * n
    if speed >= 1.4:
        assert media(err_mov) < media(err_prom)
    assert media(err_mov) < 4.5


def test_marca_en_movimiento_sin_lecturas_suficientes():
    assert G.average_moving([(-39.8, -73.2, 3, 1000)], 1000) is None
    assert G.average_moving([(-39.8, -73.2, 3, 1000 + i * .2) for i in range(3)], 1000) is None
    lejos = [(-39.8, -73.2, 3, 900 + i) for i in range(10)]
    assert G.average_moving(lejos, 1000) is None                       # lecturas de otro momento


# ------------------------------------------------------------------ recorrido
def test_siguiente_punto_y_error_de_cada_marca():
    d = dict(_plots_design(), geo=dict(TRUTH))
    tg = G.targets(d, plots=True)
    row0 = [t["key"] for t in tg if t["row"] == 0]
    row1 = [t["key"] for t in tg if t["row"] == 1]
    assert G.next_target(d, {})["key"] == "0:head"
    ms, t = {}, 0
    for k in row0[:3]:                                        # de la cabecera hacia el pie
        t += 1
        ms[k] = {"key": k, "lat": 0, "lon": 0, "acc": 1, "t": f"2026-12-29T10:00:{t:02d}"}
    assert G.next_target(d, ms)["key"] == row0[3]
    for k in row0[3:]:
        t += 1
        ms[k] = {"key": k, "lat": 0, "lon": 0, "acc": 1, "t": f"2026-12-29T10:00:{t:02d}"}
    assert G.next_target(d, ms)["key"] == "1:tail"            # ida y vuelta: la vecina desde el pie
    t += 1
    ms["1:tail"] = {"key": "1:tail", "lat": 0, "lon": 0, "acc": 1, "t": f"2026-12-29T10:00:{t:02d}"}
    assert G.next_target(d, ms)["key"] == row1[-2]            # ahora hacia la cabecera
    # una marca con la clave «also» (fin de A) cuenta como el punto compartido
    assert G.next_target(d, {"0:head": ms["0:head"], "0:p:A|0#0:b": dict(ms[row0[1]], key="0:p:A|0#0:b")},
                         row=0)["key"] == "0:p:B|0#0:b"
    assert G.next_target(d, {k: {"key": k, "t": "x"} for t_ in tg for k in [t_["key"]]}) is None
    # predicted y current_ends con las claves de parcela; error de cada marca en res
    assert set(G.current_ends(d, plots=True)) >= {"0:p:B|0#0:a", "0:p:A|0#0:b"}
    assert G.predicted(d, "0:p:A|0#0:b") == G.predicted(d, "0:p:B|0#0:a")
    walk = _walk(d, TRUTH, _stretch(d), noise=.3, seed=2)
    r = G.fit_rows(d, walk)
    assert set(r["res"]) == set(walk) and all(v < 2 for v in r["res"].values())


def test_tramos_por_parcela_iguales_en_la_web(tmp_path):
    """warp con geo["pw"] (marcas de parcelas) igual en web/trialmap.js; sin pw, como siempre."""
    import shutil
    import subprocess
    if not shutil.which("node"):
        pytest.skip("sin Node.js")
    base = {"lat": -39.8, "lon": -73.2, "bearing": 37.0, "side": -1, "k": 1.03,
            "adj": [[0.4, 0.01, -0.2, 0.003], [0, 0, 0, 0], [-0.3, -0.02, 0.1, -0.001]]}
    pw = [[[0.0, 0, 0], [12.5, 0.6, -0.15], [20.0, -0.2, 0.3], [41.0, 0, 0]], [],
          [[0.0, 0, 0], [10.0, 0.0, 0.5], [10.0, 0.4, 0.2], [33.0, 0, 0]]]
    geos = [base, dict(base, pw=pw), dict(base, pw=[]), dict(base, adj=None, pw=pw), dict(base, pw=pw[:1])]
    pts = [(r, u, v) for r in (0, 1, 2, 3) for u in (-2, 0, 5, 10, 12.5, 16, 20, 30, 33, 41, 45) for v in (0, 1.5)]
    src = open("web/trialmap.js", encoding="utf-8").read()
    fns = src[src.index("export function offset"):src.index("function centered")].replace("export ", "")
    js = tmp_path / "pw.mjs"
    js.write_text("const M_LAT = 111320;\n" + fns + f"const G = {json.dumps(geos)}, P = {json.dumps(pts)};\n"
                  "console.log(JSON.stringify(G.map((g) => P.map(([r, u, v]) => [warp(g, r, u, v), toLatLon(g, ...warp(g, r, u, v))]))));")
    out = json.loads(subprocess.run(["node", str(js)], capture_output=True, text=True, check=True).stdout)
    for g, res in zip(geos, out):
        for (r, u, v), (w, ll) in zip(pts, res):
            assert w == pytest.approx(list(T.warp(g, r, u, v)), abs=1e-12), (r, u, v)
            assert G.distance_m(*T.to_latlon(g, *T.warp(g, r, u, v)), *ll) < 1e-6
    assert out[0] == out[2]                                   # sin pw (o vacío): idéntico al de hoy


def test_marcas_tal_cual_con_los_mismos_resguardos():
    d = dict(_plots_design(), geo=dict(TRUTH))
    st = _stretch(d)
    # una marca de teléfono (±4 m) del fin de A, que está 2 m más allá que en el diseño
    m = _walk(d, TRUTH, st, only=lambda t: t["key"] == "0:p:B|0#0:a", acc=4.0)
    pond = G.fit_rows(d, m)
    p, = pond["pieces"]
    assert pond["pieces_full"] is False and p["used"] and abs(p["asked"] - 2.0) < .05
    assert abs(p["applied"] - p["asked"] * 1.5 ** 2 / (1.5 ** 2 + 16)) < .02          # 12 %
    G.set_full(d, True)
    assert G.is_full(d) and d["gps"][G.FULL_KEY] is True
    tal = G.fit_rows(d, m)
    q, = tal["pieces"]
    assert tal["pieces_full"] is True and q["applied"] == q["asked"]
    assert tal["res"]["0:p:B|0#0:a"] < .05 < 1.5 < pond["res"]["0:p:B|0#0:a"]     # el punto marcado
    # los resguardos siguen: tramo dado vuelta o increíble, y marca de otra hilera
    far = T.to_latlon(TRUTH, 44, 0)
    bad = G.fit_rows(d, {"0:p:B|0#0:b": {"key": "0:p:B|0#0:b", "lat": far[0], "lon": far[1], "acc": .2}})
    assert bad["marks_warn"] and "pw" not in bad["geo"]
    b, = bad["pieces"]
    assert not b["used"] and b["applied"] == 0 and b["asked"] > 15
    # refresh y la web (footprint_json) dan lo mismo con la opción guardada
    for k, x in m.items():
        G.set_mark(d, k, x)
    G.apply(d, tal)
    vieja = dict(d, geo={k: v for k, v in d["geo"].items() if k != "pw"})
    cerca = lambda a, b: all(x == pytest.approx(y, abs=1e-3) for ra, rb in zip(a, b)  # noqa: E731
                             for ka, kb in zip(ra, rb) for x, y in zip(ka, kb))        # marcas guardadas: 8 decimales
    assert G.refresh(vieja) and cerca(vieja["geo"]["pw"], tal["geo"]["pw"])
    web = json.loads(T.footprint_json(json.dumps(dict(vieja, geo={k: v for k, v in vieja["geo"].items() if k != "pw"}))))
    assert web["geo"]["pw"] == vieja["geo"]["pw"]
    G.set_full(d, False)
    assert G.FULL_KEY not in d["gps"] and not G.is_full(d)


def test_avisos_con_coma_decimal():
    d = dict(_plots_design(), geo=dict(TRUTH))
    far = T.to_latlon(TRUTH, 44, 0)
    lado = T.to_latlon(TRUTH, 26.6, 2 * d["row_gap"])
    for k, p in (("0:p:B|0#0:b", far), ("0:p:C|0#0:a", lado)):
        w = G.fit_rows(d, {k: {"key": k, "lat": p[0], "lon": p[1], "acc": .2}})["marks_warn"][0]["text"]
        import re
        assert re.search(r"\d,\d m", w) and not re.search(r"\d\.\d", w), w
