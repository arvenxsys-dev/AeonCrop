"""Ajustar y volver sin Kivy (gps_fit) y en JSON para la web (gps_fit.fit_json)."""
import json
import os

import gps_fit as G
import trial_design as T

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LAT, LON = -36.5, -72.1


def _d():
    d = T.normalize(json.load(open(os.path.join(ROOT, "assets", "disenos", "CANAS.json"))))
    d["geo"] = dict(T.default_geo(d, LAT, LON), bearing=0, side=T.default_side(d, 0))
    return d


def _marcar(d, k=1.03, dx=1.5):
    real = dict(d["geo"], k=k)
    for t in G.targets(d):
        if t["row"] > 1:
            continue
        la, lo = T.to_latlon(real, t["u"], t["row"] * d["row_gap"])
        G.set_mark(d, t["key"], {"lat": la, "lon": lo + dx / (T.M_LAT * 0.8), "acc": 1.0, "n": 30})


def test_ajustar_y_volver_sin_kivy(tmp_path):
    st = T.DesignStore(str(tmp_path))
    d = _d()
    assert not G.pending_fit(d)
    _marcar(d)
    assert G.pending_fit(d) and not G.can_restore(d)
    antes = dict(d["geo"])
    r = G.compute_fit(d, G.current_ends(d))                     # con fines: por hileras
    assert "rows" in r
    G.remember(d)
    G.apply(d, r)
    st.save(d)
    d = T.normalize(st.get(d["uid"]))
    assert d["geo"] != antes and G.can_restore(d) and not G.pending_fit(d)
    assert G.restore(d) and T.normalize(d)["geo"] == antes and len(G.marks(d)) == 4
    assert d["gps"]["fit_off"] and not G.pending_fit(d) and not G.restore(d)


def test_fit_json_calcular_ajustar_volver_y_tal_cual():
    d = _d()
    _marcar(d)
    antes = dict(d["geo"])
    calc = json.loads(G.fit_json(json.dumps(d), "calcular"))
    assert calc["ok"] and calc["fit"]["geo"] != antes and calc["design"]["geo"] == antes    # no guarda
    aj = json.loads(G.fit_json(json.dumps(d), "ajustar"))
    assert aj["ok"] and aj["can_restore"] and aj["design"]["geo"] == calc["fit"]["geo"]
    assert aj["design"]["gps"]["before"]["geo"] == antes
    # lo mismo que la app hace con las funciones
    d2 = json.loads(json.dumps(d))
    r = G.compute_fit(d2, {})
    G.remember(d2)
    G.apply(d2, r)
    assert T.normalize(d2)["geo"] == aj["design"]["geo"]
    vu = json.loads(G.fit_json(json.dumps(aj["design"]), "volver"))
    assert vu["ok"] and vu["design"]["geo"] == antes and not vu["can_restore"]
    assert not json.loads(G.fit_json(json.dumps(vu["design"]), "volver"))["ok"]
    tc = json.loads(G.fit_json(json.dumps(d), "tal_cual", json.dumps({"full": True})))
    assert tc["ok"] and tc["full"] and tc["design"]["gps"][G.FULL_KEY] is True
    assert not json.loads(G.fit_json(json.dumps(tc["design"]), "tal_cual", "{}"))["full"]


def test_fit_json_avisos_y_errores():
    d = _d()
    sin = json.loads(G.fit_json(json.dumps(d), "calcular"))
    assert not sin["ok"] and "marcas" in sin["error"]
    assert "desconocida" in json.loads(G.fit_json(json.dumps(d), "otra"))["error"]
    verdad = dict(d["geo"], side=-1)                              # la Hilera 1 al este
    for t in G.targets(d):
        if t["row"] in (0, 3):
            la, lo = T.to_latlon(verdad, t["u"], t["row"] * d["row_gap"])
            G.set_mark(d, t["key"], {"lat": la, "lon": lo, "acc": 1.0, "n": 20})
    r = json.loads(G.fit_json(json.dumps(d), "calcular"))
    assert r["fit"]["al_reves"] and G.AL_REVES in r["warnings"]


def test_probar_de_nuevo_no_tapa_como_estaba():
    """Ajustar, cambiar a «tal cual» y ajustar otra vez en la misma visita: «volver» llega al principio."""
    import json

    import gps_fit as G
    import trial_design as T
    d = T.new_design("Prueba", rows=2)
    for r in d["rows"]:
        r["items"] = [{"t": "plot", "code": "T1", "rep": 0, "holes": 60, "plants": 60}]
    d["geo"] = T.default_geo(d, -36.5, -72.1)
    d = T.normalize(d)
    antes = d["geo"]
    real = dict(d["geo"], lon=d["geo"]["lon"] + .00002)
    for t in G.targets(d):
        la, lo = T.to_latlon(real, t["u"], t["v"])
        G.set_mark(d, t["key"], {"lat": la, "lon": lo, "acc": 1.0, "n": 30})
    d["gps"]["fit_off"] = True
    uno = json.loads(G.fit_json(json.dumps(d), "ajustar"))
    assert uno["ok"] and uno["design"]["geo"] != antes and "fit_off" not in uno["design"]["gps"]
    dos = json.loads(G.fit_json(json.dumps(uno["design"]), "ajustar", '{"again": true}'))
    fin = json.loads(G.fit_json(json.dumps(dos["design"]), "volver"))
    assert fin["ok"] and fin["design"]["geo"] == antes


def _ajustado():
    d = _d()
    _marcar(d)
    antes = dict(d["geo"])
    aj = json.loads(G.fit_json(json.dumps(d), "ajustar"))["design"]
    return aj, antes


def test_quitar_y_corregir_reajustan_conservando_antes():
    aj, antes = _ajustado()
    k = "1:tail"
    q = json.loads(G.fit_json(json.dumps(aj), "quitar", json.dumps({"key": k})))
    assert q["ok"] and k not in G.marks(q["design"]) and q["fit"]
    assert q["design"]["geo"] != aj["geo"] and q["design"]["gps"]["before"]["geo"] == antes
    c = json.loads(G.fit_json(json.dumps(aj), "corregir", json.dumps({"key": "0:tail", "de": 2, "dn": -1})))
    m0, m1 = G.marks(aj)["0:tail"], G.marks(c["design"])["0:tail"]
    assert abs(G.distance_m(m0["lat"], m0["lon"], m1["lat"], m1["lon"]) - 5 ** .5) < .01 and m1["edited"]
    assert c["design"]["geo"] != aj["geo"] and c["design"]["gps"]["before"]["geo"] == antes
    vu = json.loads(G.fit_json(json.dumps(c["design"]), "volver"))
    assert vu["design"]["geo"] == antes                       # volver sigue llevando al principio


def test_sin_ajustar_solo_cambia_la_marca_y_la_ultima_deja_todo_igual():
    d = _d()
    _marcar(d)
    q = json.loads(G.fit_json(json.dumps(d), "quitar", json.dumps({"key": "0:head"})))
    assert q["ok"] and q["fit"] is None and q["design"]["geo"] == d["geo"]
    aj, _antes = _ajustado()
    x = aj
    for k in list(G.marks(aj)):
        x = json.loads(G.fit_json(json.dumps(x), "quitar", json.dumps({"key": k})))["design"]
    assert not G.marks(x) and x["geo"]
    ultima = json.loads(G.fit_json(json.dumps(aj), "quitar", json.dumps({"key": "1:tail"})))["design"]
    for k in [k for k in G.marks(ultima) if k != "0:head"]:
        ultima = json.loads(G.fit_json(json.dumps(ultima), "quitar", json.dumps({"key": k})))["design"]
    sola = json.loads(G.fit_json(json.dumps(ultima), "quitar", json.dumps({"key": "0:head"})))
    assert sola["ok"] and sola["fit"] is None and sola["design"]["geo"] == ultima["geo"]


def test_claves_de_parcela_also_y_marca_inexistente():
    d = dict(T.new_design("P", rows=1), geo={"lat": LAT, "lon": LON, "bearing": 0, "side": 1})
    d["rows"][0]["items"] = [{"t": "plot", "code": "A", "rep": 0, "holes": 40, "plants": 40},
                             {"t": "plot", "code": "B", "rep": 0, "holes": 40, "plants": 40}]
    d["treatments"] = [{"code": "A"}, {"code": "B"}]
    d = T.normalize(d)
    la, lo = T.to_latlon(d["geo"], 14.5, 0)
    G.set_mark(d, "0:p:A|0#0:b", {"lat": la, "lon": lo, "acc": .5, "n": 9})   # guardada con la clave «also»
    for k in ("0:p:B|0#0:a", "0:p:A|0#0:b"):
        c = json.loads(G.fit_json(json.dumps(d), "corregir", json.dumps({"key": k, "dn": 1})))
        assert c["ok"] and "0:p:A|0#0:b" in G.marks(c["design"])
    q = json.loads(G.fit_json(json.dumps(d), "quitar", json.dumps({"key": "0:p:B|0#0:a"})))
    assert q["ok"] and not G.marks(q["design"])
    no = json.loads(G.fit_json(json.dumps(d), "quitar", json.dumps({"key": "0:tail"})))
    assert not no["ok"] and "no existe" in no["error"] and no["design"] == T.normalize(d)
    assert not json.loads(G.fit_json(json.dumps(d), "corregir", json.dumps({"key": "x"})))["ok"]


def test_al_reves_no_se_aplica_al_reajustar():
    aj, _antes = _ajustado()
    verdad = dict(aj["geo"], side=-aj["geo"]["side"], adj=None)
    for t in G.targets(aj):
        if t["row"] in (0, 3):
            la, lo = T.to_latlon(verdad, t["u"], t["row"] * aj["row_gap"])
            G.set_mark(aj, t["key"], {"lat": la, "lon": lo, "acc": .5, "n": 20})
    q = json.loads(G.fit_json(json.dumps(aj), "quitar", json.dumps({"key": "1:tail"})))
    assert q["ok"] and q["fit"]["al_reves"] and G.AL_REVES in q["warnings"]
    assert q["design"]["geo"] == T.normalize(aj)["geo"]           # no se aplicó
