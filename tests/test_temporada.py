"""Temporada libre: el marcador agrupa por fecha al leer; lo guardado no cambia."""
import datetime as dt
import os

import pytest

import crops
import degree_days as gd
import phenology as ph
import season_compare as sc
import sync
import temporada as T
import timeline
from database import Database
from reporter import ReportGenerator
from tests.test_core import _device, FakeDrive, synthetic_photo

FECHAS = [(dt.date(2026, 5, 11), 89), (dt.date(2026, 11, 30), 55), (dt.date(2026, 12, 28), 65),
          (dt.date(2027, 3, 22), 81), (dt.date(2027, 4, 12), 85), (dt.date(2027, 6, 21), 89),
          (dt.date(2027, 7, 12), 0)]


@pytest.fixture(autouse=True)
def _frambuesa():
    yield
    crops.activate("frambuesa")


def _llenar(db, fechas=FECHAS):
    v = db.list_varieties()[0]["id"]
    for day, code in fechas:
        o = db.get_or_create_observation(v, db.week_for_date(day)["id"])
        db.update_observation(o["id"], bbch_code=code)
    return v


def _guardado(db):
    return db.query("SELECT id, season, week_number, start_date FROM sampling_weeks ORDER BY id")


@pytest.fixture
def cran(tmp_path):
    crops.activate("cranberry")
    db = Database(str(tmp_path / "c.sqlite3"))
    db.v = _llenar(db)
    yield db
    db.close()


def test_la_cosecha_se_ve_en_su_temporada_y_lo_guardado_no_cambia(cran):
    db, antes = cran, _guardado(cran)
    assert [o["bbch_code"] for o in db.variety_timeline(db.v, 2026)] == [55, 65, 81, 85, 89]
    assert [o["bbch_code"] for o in db.variety_timeline(db.v, 2027)] == [0]
    assert [o["bbch_code"] for o in db.variety_timeline(db.v, 2025)] == [89]
    assert db.seasons() == [2027, 2026, 2025]
    assert [(s["season"], s["records"]) for s in db.season_list(dt.date(2027, 6, 1))] == [(2027, 1), (2026, 5), (2025, 1)]
    assert db.season_list(dt.date(2027, 6, 1))[1]["current"]
    ws = db.list_weeks(2026, include_skipped=False)
    n = [w["week_number"] for w in ws]
    assert n == sorted(set(n)) and {w["season"] for w in ws} == {2026}
    assert [ph.week_short(w) for w in ws][-1] == "S25"           # la semana del año, la misma de siempre
    assert len(db.phenology_matrix(2026)) == 5 and db.count_observations(2026) == 5
    ultima = db.last_week(2026)
    assert ultima["start_date"] == "2027-06-21"
    prev = db.previous_observation(db.v, 2026, ultima["week_number"])
    assert prev["bbch_code"] == 85 and ultima["week_number"] - prev["week_number"] == 10
    assert _guardado(db) == antes


def test_al_guardar_se_usa_la_temporada_interna(cran):
    """Con cualquier semana devuelta por la app, ir y volver no crea semanas repetidas ni mal numeradas."""
    db = cran
    w = db.current_week(dt.date(2027, 4, 14))
    assert w["season"] == 2026 and w["start_date"] == "2027-04-12"
    assert db.week_for_date(dt.date(2027, 4, 14), w["season"])["id"] == w["id"]
    x = db.add_extra_week(w, dt.date(2027, 4, 15))
    assert ph.is_extra(x) and x["season"] == 2026 and db.extra_week(w)["id"] == x["id"]
    assert db.regular_week(x)["id"] == w["id"] and db.week_end(x) == dt.date(2027, 4, 18)
    assert db.next_week(w, 1)["id"] == x["id"] and db.next_week(x, 1)["start_date"] == "2027-04-19"
    recorrido = w
    for _ in range(30):
        recorrido = db.next_week(recorrido, -1)
    for _ in range(45):
        recorrido = db.next_week(recorrido, 1)
    db.ensure_visible_weeks(2026, 64)
    for r in _guardado(db):
        d = dt.date.fromisoformat(r["start_date"])
        extra = .5 if float(r["week_number"]) % 1 else 0
        assert r["season"] == ph.season_of(d), r
        assert r["week_number"] == ph.week_number_for(d, db.season_start(r["season"])) + extra, r
    n = db.query_one("SELECT COUNT(*) AS n, COUNT(DISTINCT start_date) AS d FROM sampling_weeks")
    assert n["n"] == n["d"]


def test_mover_el_marcador_y_volver_atras(cran):
    db, antes = cran, _guardado(cran)
    db.set_season_mark(2027, dt.date(2027, 4, 1))                 # la cosecha pasa a la siguiente
    assert [o["bbch_code"] for o in db.variety_timeline(db.v, 2026)] == [55, 65, 81]
    assert [o["bbch_code"] for o in db.variety_timeline(db.v, 2027)] == [85, 89, 0]
    assert db.season_window(2026) == (dt.date(2026, 7, 1), dt.date(2027, 3, 31))
    with pytest.raises(ValueError):
        db.set_season_mark(2027, dt.date(2028, 1, 1))
    db.set_season_mark(2027, None)
    assert [o["bbch_code"] for o in db.variety_timeline(db.v, 2026)] == [55, 65, 81, 85, 89]
    assert _guardado(db) == antes


@pytest.mark.parametrize("crop,mark", [("cranberry", None), ("frambuesa", (5, 20)), ("arandano", (1, 1)),
                                       ("frambuesa", (12, 31))])
def test_cada_semana_cae_en_una_sola_temporada(tmp_path, crop, mark):
    crops.activate(crop)
    db = Database(str(tmp_path / "x.sqlite3"))
    if mark:
        db.set_season_mark(2027, dt.date(2027, *mark))
    cal, d, previo = T.Calendar(db), dt.date(2024, 1, 1), 0
    while d < dt.date(2030, 1, 1):
        s = cal.season_for(d)
        assert cal.monday(s) <= d < cal.monday(s + 1) and s >= previo
        d, previo = d + dt.timedelta(days=1), s


@pytest.mark.parametrize("crop", ["frambuesa", "arandano"])
def test_con_inicio_en_abril_se_usa_lo_guardado(tmp_path, crop, monkeypatch):
    """Un cultivo que parte en abril (o quien no use otra fecha) sigue por el camino de siempre."""
    import dataclasses
    cr = crops.CROPS[crop]
    monkeypatch.setitem(crops.CROPS, crop, dataclasses.replace(
        cr, growth=dataclasses.replace(cr.growth, season_start=(4, 1))))
    crops.activate(crop)
    db = Database(str(tmp_path / "x.sqlite3"))
    _llenar(db)
    assert not T.Calendar(db).free and T.sql(db, 2026) == ("w.season=?", (2026,))
    for r in _guardado(db):
        w = db.get_week(r["id"])
        assert (w["season"], w["week_number"]) == (r["season"], r["week_number"])
    d = dt.date(2024, 1, 1)
    while d < dt.date(2029, 1, 1):
        assert db.season_for(d) == ph.season_of(d)
        d += dt.timedelta(days=1)
    assert db.season_window(2026) == ph.season_bounds(2026) and gd.season_end(2026) == dt.date(2027, 3, 31)


def test_frambuesa_con_marcador_movido(tmp_path):
    """Segunda cosecha hasta mayo: la persona corre el inicio y solo cambia ese año."""
    db = Database(str(tmp_path / "x.sqlite3"))
    v = _llenar(db)
    db.set_season_mark(2027, dt.date(2027, 5, 17))
    assert [o["bbch_code"] for o in db.variety_timeline(v, 2026)] == [55, 65, 81, 85]
    assert [o["bbch_code"] for o in db.variety_timeline(v, 2027)] == [89, 0]


@pytest.mark.parametrize("crop", ["frambuesa", "arandano"])
def test_inicio_sugerido_1_de_junio(tmp_path, crop):
    crops.activate(crop)
    db = Database(str(tmp_path / "x.sqlite3"))
    v = _llenar(db)
    antes = _guardado(db)
    assert db.season_window(2026) == (dt.date(2026, 6, 1), dt.date(2027, 5, 31))
    assert [o["bbch_code"] for o in db.variety_timeline(v, 2026)] == [55, 65, 81, 85]    # abril incluido
    assert [o["bbch_code"] for o in db.variety_timeline(v, 2027)] == [89, 0]
    assert db.season_for(dt.date(2026, 5, 20)) == 2025 and gd.season_end(2026) == dt.date(2027, 5, 31)
    assert _guardado(db) == antes


def test_base_de_arandano_provisional(tmp_path):
    clima = [{"day": "2026-09-01", "tmean": 12}, {"day": "2026-09-02", "tmean": 6}]
    assert gd.Series(clima, 2026).total == 8 and gd.tbase_txt() == "5 °C"
    crops.activate("arandano")
    s = gd.Series(clima, 2026)
    assert (s.tbase, s.total) == (7, 5) and gd.tbase_txt() == "7 °C (provisional)"
    db = Database(str(tmp_path / "x.sqlite3"))
    _llenar(db)
    anterior = [{"day": "2025-09-01", "tmean": 12}, {"day": "2025-09-02", "tmean": 7}]
    assert gd.analyze(db, 2026, clima, anterior)["vs_prev"]["prev"] == 5     # la anterior, con la misma base
    for package in ("html", "pdf"):
        r = ReportGenerator(db, str(tmp_path / package)).degree_days(2026, clima, anterior, package=package)
        if package == "html":
            assert "7 °C (provisional)" in open(r.path, encoding="utf-8").read()


def test_informes_de_cranberry(cran, tmp_path):
    db, antes = cran, _guardado(cran)
    foto = synthetic_photo(89, "detail", str(tmp_path / "f.jpg"), 0)
    o = db.get_or_create_observation(db.v, db.week_for_date(dt.date(2027, 6, 21))["id"])
    db.add_photo(o["id"], "detail", foto)
    clima = [{"day": (dt.date(2026, 9, 1) + dt.timedelta(days=i)).isoformat(), "tmean": 12} for i in range(330)]
    for package in ("html", "pdf"):
        g = ReportGenerator(db, str(tmp_path / package))
        m = g.matrix(2026, package=package)
        f = g.variety(db.v, 2026, package=package)
        mes = g.monthly(2026, 2027, 6, package=package)
        sem = g.weekly(db.week_for_date(dt.date(2027, 6, 21))["id"], package=package)
        assert all(os.path.getsize(x.path) for x in (m, f, mes, sem))
        if package == "html":
            for x in (m, f):
                assert "Semana 25" in open(x.path, encoding="utf-8").read()
    tl = timeline.build(db, 2026, clima)
    assert tl["units"][0]["frames"][-1]["day"] == "2027-06-21" and tl["last"] == "2027-06-30"
    assert gd.analyze(db, 2026, clima)["units"][0]["cells"][-1]["hit"]["day"] == dt.date(2027, 6, 21)
    assert sc.available_seasons(db, 2027) == [2026, 2025]
    ids = {r["id"] for r in antes}
    assert [r for r in _guardado(db) if r["id"] in ids] == antes


@pytest.mark.parametrize("crop", ["frambuesa", "cranberry"])
def test_informe_por_fechas_libres(tmp_path, crop):
    crops.activate(crop)
    db = Database(str(tmp_path / "x.sqlite3"))
    _llenar(db)
    g = ReportGenerator(db, str(tmp_path / "out"))
    html = open(g.period_dates(dt.date(2027, 7, 18), dt.date(2027, 3, 1)).path, encoding="utf-8").read()
    for s in ("Semana 12", "Semana 15", "Semana 25", "Semana 28", "fechas elegidas"):
        assert s in html
    assert "Semana 53" not in html
    assert g.period_dates(dt.date(2027, 3, 1), dt.date(2027, 7, 18), package="pdf").path.endswith(".pdf")
    with pytest.raises(ValueError):
        g.period_dates(dt.date(2023, 1, 1), dt.date(2023, 2, 1))
    assert getattr(db, "date_range", None) is None                 # la base de la app sigue normal
    for r in _guardado(db):
        d = dt.date.fromisoformat(r["start_date"])
        assert (r["season"], r["week_number"]) == (ph.season_of(d), ph.week_number_for(d, db.season_start(r["season"])))


def test_mediciones_y_mapa(cran):
    db = cran
    m = db.add_measure("Calibre", "table", ["mm"])
    abril = db.week_for_date(dt.date(2027, 4, 12))
    db.add_entry(m, abril["id"], db.v, data={"mm": "18"})
    e, = db.list_entries(m, season=2026)
    assert (e["season"], e["week_number"]) == (2026, abril["week_number"])
    assert db.list_entries(m, season=2027) == []
    assert db.measure_counts(2026) == {db.v: 1} and db.measure_counts(2027) == {}


def test_datos_por_anio_se_avisan_y_se_pasan_a_mano(cran):
    db = cran
    db.save_metrics(db.v, 2027, historical_yield=3.5)
    db.set_custom_field(db.v, 2027, "Brix", "9", "°Bx")
    db.set_custom_field(db.v, 2026, "Color", "rojo", "")
    db.set_custom_field(db.v, 2027, "Color", "rosado", "")
    db.execute("UPDATE variety_metrics SET updated_at='2027-05-10T10:00:00'")
    db.execute("UPDATE custom_fields SET updated_at='2027-05-10T10:00:00'")
    assert len(T.annual_pending(db, 2026, db.v)) == 3
    assert not (db.get_metrics(db.v, 2026) or {}).get("historical_yield")      # nada se mueve solo
    assert T.move_annual(db, 2026, db.v) == (2, 1)                             # «Color» ya existía
    assert db.get_metrics(db.v, 2026)["historical_yield"] == 3.5
    assert {f["key"]: f["value"] for f in db.list_custom_fields(db.v, 2026)} == {"Brix": "9", "Color": "rojo"}
    db.execute("UPDATE custom_fields SET updated_at='2027-08-10T10:00:00'")
    assert T.annual_pending(db, 2026) == []                                    # escrito ya en la otra


def test_viaja_con_la_sincronizacion_y_no_la_cambia(tmp_path):
    crops.activate("cranberry")
    fake = FakeDrive()
    cel, cws, copen, _ = _device(tmp_path, "cel", fake)
    pc, pws, popen, _ = _device(tmp_path, "pc", fake)
    a = copen(cws.by_code("NV"))
    v = _llenar(a)
    a.set_season_mark(2027, dt.date(2027, 8, 2))
    cel.run()
    pc.run()
    b = popen(pws.by_code("NV"))
    assert b.season_window(2027)[0] == dt.date(2027, 8, 2)
    uid = a.query_one("SELECT uid FROM varieties WHERE id=?", (v,))["uid"]
    w = b.query_one("SELECT id FROM varieties WHERE uid=?", (uid,))["id"]
    assert [o["bbch_code"] for o in b.variety_timeline(w, 2026)] == [55, 65, 81, 85, 89, 0]
    interno = {(r["start_date"], r["season"], r["week_number"]) for r in _guardado(a)}
    assert {(r["start_date"], r["season"], r["week_number"]) for r in _guardado(b)} >= {
        x for x in interno if x[0] in {d.isoformat() for d, _c in FECHAS}}
    assert not a.query("SELECT 1 FROM sync_dirty") and sync.SETTING_PREFIXES.count("trial_") == 1


def test_marcador_invalido_se_ignora(cran):
    cran.set_setting("trial_season_start:2027", "cualquier cosa")
    cran.set_setting("trial_season_start:2028", "2031-01-01")
    assert T.marks(cran) == {} and cran.season_for(dt.date(2027, 6, 1)) == 2026


@pytest.mark.parametrize("crop", ["frambuesa", "cranberry"])
def test_abrir_una_temporada_vacia_no_cae_en_la_anterior(crop, tmp_path):
    import crops
    crops.activate(crop)
    db = Database(str(tmp_path / "v.sqlite3"), seed_crop=crop)
    try:
        for season in (2024, 2026, 2028):
            week = db.first_week_of(season)
            assert week["season"] == season
        if crop == "frambuesa":
            assert db.first_week_of(2026)["start_date"][:10] == "2026-06-01"
        else:
            db.set_season_mark(2026, dt.date(2026, 8, 13))                           # jueves
            assert db.first_week_of(2026)["season"] == 2026
            assert db.first_week_of(2026)["start_date"][:10] == "2026-08-10"
    finally:
        crops.activate("frambuesa")


@pytest.mark.parametrize("cual", ["marcador", "primera_semana"])
def test_volver_a_lo_sugerido_viaja_entre_equipos(tmp_path, cual):
    """Mover en un equipo, sincronizar, volver a lo sugerido y sincronizar en ambos sentidos."""
    crops.activate("cranberry")
    fake = FakeDrive()
    cel, cws, copen, _ = _device(tmp_path, "cel", fake)
    pc, pws, popen, _ = _device(tmp_path, "pc", fake)
    a, b = copen(cws.by_code("NV")), popen(pws.by_code("NV"))
    _llenar(a)
    movida = dt.date(2026, 8, 3)
    if cual == "marcador":
        mover, leer = (lambda db, d: db.set_season_mark(2026, d)), (lambda db: db.season_window(2026)[0])
        sugerido = dt.date(2026, 7, 1)
    else:
        mover, leer = (lambda db, d: db.set_first_week(2026, d)), (lambda db: db.first_week_date(2026))
        sugerido = None

    def ambos():
        cel.run()
        pc.run()
        cel.run()

    mover(a, movida)
    ambos()
    assert leer(a) == leer(b) == movida
    mover(b, None)                                  # vuelve a lo sugerido en el OTRO equipo
    ambos()
    assert leer(a) == leer(b) == sugerido
    pc.run()
    cel.run()
    assert leer(a) == leer(b) == sugerido           # y no vuelve la fecha movida
    mover(a, movida)                                # se puede mover de nuevo
    ambos()
    assert leer(b) == movida


def test_el_nulo_se_lee_como_automatico(tmp_path):
    """Lo que hace la versión anterior (y la app estable): «if raw» sobre el ajuste."""
    db = Database(str(tmp_path / "x.sqlite3"))
    db.set_first_week(2026, dt.date(2026, 9, 14))
    db.set_first_week(2026, None)
    db.set_season_mark(2026, None)
    raw = db.get_setting("first_week:2026")
    assert raw is None and db.first_week_date(2026) is None and T.marks(db) == {}
    assert db.query_one("SELECT value FROM settings WHERE key='first_week:2026'")["value"] == "null"
