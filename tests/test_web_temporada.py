"""Temporada libre en la web: misma temporada visible que temporada.py; se guarda siempre la interna."""
import datetime as dt
import json
import os
import sys

import pytest

import crops
import phenology as ph
import sync
import temporada as T
from database import Database
from tests.test_core import synthetic_photo
from tests.test_web import NODE, ROOT, _node

sys.path.insert(0, os.path.join(ROOT, "tools", "web"))
nodo = pytest.mark.skipif(NODE is None, reason="sin Node.js")
FECHAS = [dt.date(2026, 5, 11), dt.date(2026, 7, 13), dt.date(2026, 11, 30), dt.date(2027, 3, 22), dt.date(2027, 4, 12),
          dt.date(2027, 6, 21), dt.date(2027, 7, 12)]
MARCAS = [{}, {2027: dt.date(2027, 8, 4)}, {2026: dt.date(2026, 1, 1), 2027: dt.date(2027, 12, 31)}]
CASOS = [(c, i) for c in crops.CROPS for i in range(len(MARCAS))]


@pytest.fixture(autouse=True)
def _frambuesa():
    yield
    crops.activate("frambuesa")


def _base(path, crop, marcas):
    crops.activate(crop)
    db = Database(str(path), seed_crop=crop)
    v = db.list_varieties()[0]
    for d in FECHAS:
        o = db.get_or_create_observation(v["id"], db.week_for_date(d)["id"])
        db.update_observation(o["id"], bbch_code=65)
    for s, d in marcas.items():
        db.set_season_mark(s, d)
    db.set_setting("trial_season_start:2025", "cualquier cosa")       # no sirven: se ignoran en los dos
    db.set_setting("trial_season_start:2028", "2031-01-01")
    return db, v


@nodo
def test_misma_temporada_que_la_app_y_se_guarda_la_interna(tmp_path):
    dias = [dt.date(2025, 1, 1) + dt.timedelta(days=i) for i in range(1500)]
    temporadas = [2025, 2026, 2027, 2028]
    guardar = ["2027-04-19", "2027-05-10", "2027-06-28", "2027-07-05", "2026-04-06"]
    with open(os.path.join(ROOT, "web", "bbch.json"), encoding="utf-8") as fh:
        web = json.load(fh)["crops"]
    dbs, cases = [], []
    for crop, i in CASOS:
        db, v = _base(tmp_path / f"{crop}{i}.sqlite3", crop, MARCAS[i])
        dbs.append((crop, db, v))
        cases.append({"start": web[crops.get(crop).app]["season_start"], "variety": v["uid"],
                      "bundle": sync.export_changes(db, str(tmp_path))})
    rango = ["2027-07-18", "2027-03-24"]
    res = _node("season", {"cases": cases, "dates": [d.isoformat() for d in dias], "seasons": temporadas, "save": guardar,
                           "range": rango}, tmp_path)
    assert res["bad"] == "El inicio de la temporada 2027-2028 debe ser un día de 2027."
    for (crop, db, v), js in zip(dbs, res["out"]):
        crops.activate(crop)
        cal = T.Calendar(db)
        assert js["of"] == [cal.season_for(d) for d in dias], crop
        assert js["windows"] == [[d.isoformat() for d in db.season_window(s)] for s in temporadas], crop
        for s in temporadas:
            app = [w["start_date"][:10] for w in db.list_weeks(s, include_skipped=False)]
            con = [d for d in FECHAS if cal.season_for(d) == s]
            assert [w for w in js["weeks"][str(s)] if dt.date.fromisoformat(w) in con] == [d.isoformat() for d in con], (crop, s)
            assert not con or set(app) <= set(js["weeks"][str(s)]), (crop, s)
        assert set(js["list"]) >= {cal.season_for(d) for d in FECHAS}
        assert js["range"][0] == "2027-03-22" and js["range"][-1] == "2027-07-12"
        # Lo guardado en la web lleva la temporada interna, y la app lo recibe con su número de siempre.
        for w, ch in zip(guardar, js["saved"]):
            d = dt.date.fromisoformat(w)
            sem = [c for c in ch if c["entity"] == "sampling_weeks"]
            assert [c["data"]["season"] for c in sem] == [ph.season_of(d)] * len(sem)
            sync.apply_changes(db, {"device": "webtest", "changes": ch, "settings": {}}, str(tmp_path), week_for_date=db.week_for_date)
            r = db.query_one("SELECT season, week_number FROM sampling_weeks WHERE start_date=?", (w,))
            assert (r["season"], r["week_number"]) == (ph.season_of(d), ph.week_number_for(d, db.season_start(ph.season_of(d))))
        # El inicio movido en la web llega a la app, y «Volver al sugerido» también.
        sync.apply_changes(db, js["move"], str(tmp_path), week_for_date=db.week_for_date)
        assert T.marks(db)[2027] == dt.date(2027, 8, 2)
        sync.apply_changes(db, js["reset"], str(tmp_path), week_for_date=db.week_for_date)
        assert 2027 not in T.marks(db)


@pytest.mark.parametrize("crop,marca", [("cranberry", None), ("cranberry", dt.date(2027, 8, 4)), ("frambuesa", None)])
def test_fotos_y_pdf_de_la_web_usan_la_temporada_visible(tmp_path, monkeypatch, crop, marca):
    db, v = _base(tmp_path / "a.sqlite3", crop, {2027: marca} if marca else {})
    for i, d in enumerate(FECHAS):
        o = db.get_or_create_observation(v["id"], db.week_for_date(d)["id"])
        db.set_photo(o["id"], "detail", synthetic_photo(65, "detail", str(tmp_path / f"f{i}.jpg"), i))
    monkeypatch.setenv("AEONCROP_DATA", str(tmp_path / "web"))
    import webreport
    monkeypatch.setattr(webreport, "DATA", str(tmp_path / "web"))
    monkeypatch.setattr(webreport, "_dbs", {})
    webreport.use_crop(crops.get(crop).app)
    try:
        webreport.load("AM", json.dumps({"code": "AM", "name": "E", "profile": "ensayo"}),
                       json.dumps([["b", sync.export_changes(db, str(tmp_path))]]))
        def n(kind, arg="", season=2026):
            return len(json.loads(webreport.photos("AM", kind, arg, season)))
        cal = T.Calendar(db)
        for s in (2025, 2026, 2027):
            assert n("matrix", season=s) == sum(cal.season_for(d) == s for d in FECHAS), s
        assert n("season_compare", season=2026) == sum(cal.season_for(d) <= 2026 for d in FECHAS)
        assert n("period", "2027-07-18|2027-03-24") == 4                    # cruza temporadas; semanas completas
        for kind, arg in (("matrix", ""), ("period", "2027-03-24|2027-07-18")):
            with open(webreport.report("AM", kind, arg, 2026), "rb") as f:
                assert f.read(5) == b"%PDF-"
        with pytest.raises(ValueError, match="No hay registros entre esas fechas"):
            webreport.report("AM", "period", "2023-01-01|2023-02-01", 2026)
    finally:
        webreport.use_crop("Frambuesa")
