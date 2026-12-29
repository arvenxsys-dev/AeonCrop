"""Correcciones de cranberry (investigacion/cranberry.md): valores iniciales de rendimiento,
hitos de los informes, escala BBCH y estados que no se sugieren. Frambuesa y arándano, igual."""
import datetime as dt
import random

import numpy as np
import pytest

import crops
import degree_days as gd
import phenology as ph
import rendimiento as R
import season_compare as sc
from reporter import ReportGenerator
from database import Database
from tests.test_core import synthetic_photo
from workspaces import Workspaces


@pytest.fixture
def cran():
    crops.activate("cranberry")
    yield
    crops.activate("frambuesa")


# ---------------------------------------------------------------- valores iniciales
def _iniciales(d):
    s = d.get_set(d.new_set())
    return s["fruit_set"], s["fruit_g"]


@pytest.mark.parametrize("crop,da", [("cranberry", (35, 1.6)), ("frambuesa", (80, 4)), ("arandano", (80, 1.8))])
def test_valores_iniciales(tmp_path, crop, da):
    assert _iniciales(R.YieldDB(str(tmp_path), crop)) == da


def _antigua(tmp_path, crop="cranberry", **last):
    """Una base como la dejaba la versión anterior: con una estimación y su «último usado»."""
    d = R.YieldDB(str(tmp_path), crop)
    sid = d.new_set(fruit_g=last["fruit_g"], fruit_set=80, plants_ha=10000)
    d.add_photo(sid, synthetic_photo(61, "detail", str(tmp_path / "f.jpg"), 0))
    d.set_counts(d.photos(sid)[0]["id"], {"gancho": 10, "flor": 6, "fruto_verde": 4})
    d.set_setting("yield_last", last)
    d.execute("DELETE FROM settings WHERE key='yield_defaults_fixed'")
    antes = d.result(sid)
    d.close()
    return sid, antes


def test_ultimo_usado_antiguo_pasa_al_nuevo_una_vez(tmp_path):
    sid, antes = _antigua(tmp_path, fruit_g=1.2, fruit_set=80.0, plants_ha=5000)
    d = R.YieldDB(str(tmp_path), "cranberry")
    nuevo = d.new_set()
    s = d.get_set(nuevo)
    assert (s["fruit_set"], s["fruit_g"], s["plants_ha"]) == (35, 1.6, 5000)
    assert d.result(sid) == antes                        # la ya guardada da lo mismo
    d.update_set(sid, notes="poda", sector="Norte", fruit_set=80, fruit_g=1.2)      # sin cambiar valores
    assert _iniciales(d) == (35, 1.6)                    # anotar en la antigua no trae el 80
    d.update_set(nuevo, fruit_set=80)                    # elegido a propósito
    d.update_set(nuevo, fruit_g=1.2)
    d.close()
    d = R.YieldDB(str(tmp_path), "cranberry")
    assert _iniciales(d) == (80, 1.2)


def test_ultimo_usado_propio_se_respeta(tmp_path):
    _antigua(tmp_path, fruit_g=2.0, fruit_set=45.0, plants_ha=None)
    assert _iniciales(R.YieldDB(str(tmp_path), "cranberry")) == (45, 2.0)


def test_cambia_solo_el_que_era_inicial(tmp_path):
    _antigua(tmp_path, fruit_g=2.0, fruit_set=80.0, plants_ha=None)
    assert _iniciales(R.YieldDB(str(tmp_path), "cranberry")) == (35, 2.0)


def test_cuaja_vacia(tmp_path):
    """Una fila sin cuaja se sigue calculando con 80 %; una nueva nunca nace vacía."""
    assert R.estimate({"flor": 10}, 1.2, None, 100, None)["per_plant"] == 8
    _antigua(tmp_path, fruit_g=1.2, fruit_set=None, plants_ha=None)
    assert _iniciales(R.YieldDB(str(tmp_path), "cranberry")) == (35, 1.6)


@pytest.mark.parametrize("crop,g", [("frambuesa", 4.0), ("arandano", 1.8)])
def test_otros_cultivos_siguen_igual(tmp_path, crop, g):
    _antigua(tmp_path, crop, fruit_g=1.2, fruit_set=80.0, plants_ha=None)
    d = R.YieldDB(str(tmp_path), crop)
    assert _iniciales(d) == (80, 1.2)
    sid = d.new_set(fruit_g=g, fruit_set=60, plants_ha=7000)
    d.update_set(sid, notes="x")                         # aquí sí se toman todos sus valores
    assert d.get_setting("yield_last") == {"fruit_g": g, "fruit_set": 60, "plants_ha": 7000}


# ---------------------------------------------------------------- hitos
LARGOS = [(51, "Botón floral visible"), (61, "Inicio de floración"), (65, "Plena flor"), (71, "Cuaja"),
          (81, "Inicio de coloración"), (891, "Fruta madura (10 %)")]
CORTOS = [(51, "Botón floral"), (61, "Inicio floración"), (65, "50 % de flores"), (71, "Cuajado"),
          (81, "Inicio coloración"), (891, "Inicio cosecha")]


@pytest.mark.parametrize("crop", ["frambuesa", "arandano"])
def test_hitos_de_los_otros_no_cambian(crop):
    crops.activate(crop)
    assert ph.milestones() == LARGOS and ph.milestones(short=True) == CORTOS


def test_hitos_de_cranberry(cran, tmp_path):
    codigos = [51, 61, 65, 71, 81, 85, 89]
    for short in (False, True):
        assert [c for c, _n in ph.milestones(short)] == codigos
    assert set(codigos) <= {c for c, *_ in ph.BBCH_SCALE}          # todos existen en su escala
    db = Database(str(tmp_path / "c.sqlite3"))
    v = db.list_varieties()[0]["id"]
    db.set_season_start(2026, dt.date(2026, 9, 7))
    for day, code in ((dt.date(2026, 12, 28), 65), (dt.date(2027, 3, 15), 81), (dt.date(2027, 3, 22), 85)):
        o = db.get_or_create_observation(v, db.week_for_date(day)["id"])
        db.update_observation(o["id"], bbch_code=code)
    res = gd.analyze(db, 2026, [])
    u = res["units"][0]
    assert [c["code"] for c in u["cells"] if c["hit"]] == [51, 61, 65, 71, 81, 85]
    assert gd.next_milestone(u)[:2] == (89, "Cosecha")
    cmp_ = sc.compare(db, 2026, {}, [2025])
    assert [c for c, _n in cmp_["milestones"]] == codigos
    from reporter import ReportGenerator
    for package in ("html", "pdf"):
        for r in (ReportGenerator(db, str(tmp_path / package)).matrix(2026, package=package),
                  ReportGenerator(db, str(tmp_path / package)).degree_days(2026, [], package=package)):
            if package == "html":
                html = open(r.path, encoding="utf-8").read()
                assert "Más de la mitad roja" in html and "89-1" not in html


# ---------------------------------------------------------------- fechas propias del cultivo
def _registro(db, day, code):
    v = db.list_varieties()[0]["id"]
    o = db.get_or_create_observation(v, db.week_for_date(day)["id"])
    db.update_observation(o["id"], bbch_code=code)


def test_la_cosecha_de_abril_a_junio_cuenta_en_su_temporada(cran, tmp_path):
    db = Database(str(tmp_path / "c.sqlite3"))
    for day, code in ((dt.date(2026, 5, 11), 89), (dt.date(2026, 12, 28), 65), (dt.date(2027, 3, 15), 85),
                      (dt.date(2027, 6, 21), 89), (dt.date(2027, 12, 27), 65)):
        _registro(db, day, code)
    semanas = db.query("SELECT season, week_number, start_date FROM sampling_weeks ORDER BY id")
    clima = [{"day": (dt.date(2026, 9, 1) + dt.timedelta(days=i)).isoformat(), "tmean": 12} for i in range(330)]
    res = gd.analyze(db, 2026, clima)
    cosecha = res["units"][0]["cells"][-1]
    assert cosecha["code"] == 89 and cosecha["hit"]["day"] == dt.date(2027, 6, 21)
    assert res["series"].last == dt.date(2027, 6, 30) and res["tbase"] == 5
    assert cosecha["hit"]["gdd"] == pytest.approx(7 * 294)         # 1-sep a 21-jun, ambos incluidos
    assert [p["day"] for p in gd.analyze(db, 2027, [])["units"][0]["points"]] == [dt.date(2027, 12, 27)]
    assert sc.available_seasons(db, 2027) == [2026, 2025]
    # solo lee: las semanas guardadas quedan como estaban
    assert db.query("SELECT season, week_number, start_date FROM sampling_weeks ORDER BY id") == semanas


def test_cada_cultivo_usa_su_base_y_su_inicio(monkeypatch):
    """Con valores de prueba: nada queda fijo en los de frambuesa."""
    import dataclasses
    otro = dataclasses.replace(crops.CROPS["arandano"], growth=crops.Growth(10.0, (10, 15), (6, 1)))
    monkeypatch.setitem(crops.CROPS, "arandano", otro)
    crops.activate("arandano")
    s = gd.Series([{"day": "2026-10-14", "tmean": 30}, {"day": "2026-10-15", "tmean": 12}], 2026)
    assert (s.total, s.tbase, gd.start_txt(), gd.season_end(2026)) == (2, 10, "15 de octubre", dt.date(2027, 5, 31))


# ---------------------------------------------------------------- tope de calor
def test_tope_de_29_4_a_la_maxima(cran, tmp_path):
    dias = [{"day": "2026-09-01", "tmin": 2, "tmax": 33},          # (29,4 + 5) / 2 − 5 = 12,2
            {"day": "2026-09-02", "tmin": 10, "tmax": 20},         # sin recorte: 10
            {"day": "2026-09-03", "tmin": -3, "tmax": 4},          # (4 + 5) / 2 − 5 < 0: 0
            {"day": "2026-09-05", "tmean": 35}]                    # solo la media: 35 → 29,4 − 5
    s = gd.Series(dias, 2026)
    assert [round(d["gdd"], 2) for d in s.days] == [12.2, 10, 0, 11.95, 24.4]   # el 4: entre 4,5 y 29,4
    assert s.days[0]["tmean"] == 17.5                                         # el gráfico, la media real
    db = Database(str(tmp_path / "c.sqlite3"))
    html = open(ReportGenerator(db, str(tmp_path / "h")).degree_days(2026, dias).path, encoding="utf-8").read()
    assert "como mucho 29,4 °C" in html


@pytest.mark.parametrize("crop", ["frambuesa", "arandano"])
def test_sin_tope_en_los_otros(crop):
    crops.activate(crop)
    s = gd.Series([{"day": "2026-09-01", "tmin": 2, "tmax": 33}], 2026)
    assert s.days[0]["gdd"] == 17.5 - crops.current().growth.tbase and "media menos" in gd.method_txt()


# ---------------------------------------------------------------- escala
def test_escala_de_cranberry():
    por = {c: (n, d) for c, n, d, _k in ph.BBCH_CRAN}
    assert len(por) == 25 and [c for c, *_ in ph.BBCH_CRAN] == sorted(por)
    assert por[8] == ("Yema hinchada", "La yema crece y sus escamas empiezan a separarse.")
    assert por[7][0] == "V2 · Yema blanca" and "todavía no crece" in por[7][1]
    assert por[9][0] == "V3 · Repollo" and "2 mm" in por[9][1]
    assert por[51][0] == "V7 · Cuello rugoso · UP1 Pre gancho" and "1,3 cm" in por[51][1]
    assert {93, 99} <= set(por)


def _version_anterior(ws):
    s = ws.shared
    s.execute("DELETE FROM bbch_stages WHERE code=8")
    s.execute("UPDATE bbch_stages SET description='texto antiguo' WHERE code IN (7, 9, 51)")
    s.upsert_bbch(9, "Mi repollo", "lo mío", source="user")
    s.execute("INSERT OR REPLACE INTO meta(key, value) VALUES ('bbch_scale', '5')")


@pytest.mark.parametrize("abierto", ["cranberry", "frambuesa", "arandano"])
def test_escala_al_dia_sin_pisar_lo_editado(tmp_path, abierto):
    """También si la base de cranberry se abre al sincronizar con OTRO cultivo en pantalla."""
    crops.activate("cranberry")
    ws = Workspaces(str(tmp_path / "c"), "cranberry")
    db = ws.open(ws.last())
    v = db.list_varieties()[0]["id"]
    w = db.week_for_date(dt.date(2027, 5, 24))
    o = db.get_or_create_observation(v, w["id"])["id"]
    db.update_observation(o, bbch_code=93, bbch_label=ph.bbch_label(93, db.bbch_names()))
    antes = db.get_observation(v, w["id"])
    db.close()
    _version_anterior(ws)
    ws.close()
    crops.activate(abierto)
    ws = Workspaces(str(tmp_path / "c"), "cranberry")
    esc = {r["code"]: r for r in ws.shared.list_bbch()}
    assert set(esc) == {c for c, *_ in ph.BBCH_CRAN}
    assert esc[8]["label"] == "Yema hinchada" and "todavía no crece" in esc[7]["description"]
    assert (esc[9]["label"], esc[9]["description"], esc[9]["source"]) == ("Mi repollo", "lo mío", "user")
    db = ws.open(ws.last())
    ahora = db.get_observation(v, w["id"])
    assert (ahora["bbch_code"], ahora["bbch_label"]) == (93, antes["bbch_label"])


def test_base_nueva_de_otro_cultivo_con_frambuesa_abierta(tmp_path):
    ws = Workspaces(str(tmp_path / "a"), "arandano")
    assert [r["code"] for r in ws.shared.list_bbch()] == [c for c, *_ in ph.BBCH_BLUE]


# ---------------------------------------------------------------- estados que no se sugieren
def test_93_y_99_no_se_sugieren(cran, tmp_path):
    from ai_classifier import PhenologyClassifier
    from ai_game import DailyChallenge
    assert max(ph.expected_bbch_for_week(n) for n in range(1, 54)) == 89
    db = Database(str(tmp_path / "c.sqlite3"))
    clf = PhenologyClassifier(db)
    foto = synthetic_photo(89, "detail", str(tmp_path / "f.jpg"), 0)
    solo = clf.probabilities(foto)
    for code in (93, 99):                                # referencias idénticas a la foto
        clf.add_reference(foto, code)
    assert clf.probabilities(foto) == solo and not {93, 99} & set(solo)
    for previo in (None, (93, 37), (99, 37)):
        s = clf.suggest(foto, 38, previo, notes="aborto pedunculo frutos secos")
        assert not {93, 99} & {c for c, _p in s.top}
        assert s.components["temporal"]["mode"] == "calendario"
    assert {93, 99} <= {r["code"] for r in db.list_bbch()}         # a mano siguen
    juego = DailyChallenge(db, lambda: clf)
    assert not {93, 99} & set(juego._target_codes(38, 40, random.Random(1)))
    foto_ctx = {"id": 1, "path": foto, "bbch_code": 93, "variety_name": "Stevens", "start_date": "2027-05-24"}
    for semilla in range(30):
        _k, p = juego._identify_payload(dict(foto_ctx, bbch_code=None), random.Random(semilla))
        assert not {93, 99} & set(p["options"])
    _k, p = juego._identify_payload(foto_ctx, random.Random(1))
    assert 93 in p["options"] and 99 not in p["options"]           # la respuesta correcta sí va


@pytest.mark.parametrize("crop,escala,fin", [("frambuesa", ph.BBCH_RUBUS, 97), ("arandano", ph.BBCH_BLUE, 89)])
def test_los_otros_sugieren_su_escala(tmp_path, crop, escala, fin):
    from ai_classifier import PhenologyClassifier
    crops.activate(crop)
    db = Database(str(tmp_path / "x.sqlite3"))
    clf = PhenologyClassifier(db)
    foto = synthetic_photo(89, "detail", str(tmp_path / "f.jpg"), 0)
    p = clf.probabilities(foto)
    assert set(p) == {c for c, *_ in escala} - ph.NOT_OFFERED and np.isclose(sum(p.values()), 1)
    assert not ph.NO_SUGGEST and ph.expected_bbch_for_week(53) == fin
