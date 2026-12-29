"""Frambuesa: 82, 83 y 87 no se ofrecen ni se sugieren; lo guardado con ellos queda igual."""
import datetime as dt
import random

import pytest

import crops
import phenology as ph
from database import Database
from tests.test_core import synthetic_photo

FUERA = {82, 83, 87}


@pytest.fixture
def db(tmp_path):
    d = Database(str(tmp_path / "x.sqlite3"))
    yield d
    d.close()


def test_no_se_ofrecen_pero_siguen_en_la_escala(db):
    todos, ofrecidos = [r["code"] for r in db.list_bbch()], [r["code"] for r in db.offered_bbch()]
    assert FUERA <= set(todos) and [c for c in todos if c not in FUERA] == ofrecidos
    assert {8, 9, 65, 69} <= set(ofrecidos)
    assert [r["code"] for r in db.offered_bbch(current=87)] == [c for c in todos if c not in {82, 83}]


def test_lo_guardado_se_muestra_igual(db, tmp_path):
    from reporter import ReportGenerator
    v = db.list_varieties()[0]["id"]
    w = db.week_for_date(dt.date(2027, 1, 4))
    o = db.get_or_create_observation(v, w["id"])["id"]
    db.update_observation(o, bbch_code=87, bbch_label=ph.bbch_label(87, db.bbch_names()))
    path = db.path
    db.close()
    db2 = Database(path)
    try:
        assert db2.get_observation(v, w["id"])["bbch_label"] == "BBCH 87: Madurez de cosecha"
        html = open(ReportGenerator(db2, str(tmp_path / "o")).matrix(2026).path, encoding="utf-8").read()
        assert ">87<" in html.replace(" ", "").replace("\n", "")
    finally:
        db2.close()


def test_no_se_sugieren_y_las_referencias_siguen_contando(db, tmp_path):
    from ai_classifier import PhenologyClassifier
    from ai_game import DailyChallenge
    clf = PhenologyClassifier(db)
    foto = synthetic_photo(87, "detail", str(tmp_path / "f.jpg"), 0)
    clf.add_reference(foto, 87)
    s = clf.suggest(foto, 18, (87, 17))
    assert not FUERA & {c for c, _p in s.top} and not FUERA & set(clf.probabilities(foto))
    assert s.components["knn"]["n_refs"] == 1 and s.components["temporal"]["previous"] == 87
    assert s.code in (84, 85, 86, 89)                       # la referencia 87 empuja a sus vecinos
    assert db.reference_counts() == {87: 1}
    juego = DailyChallenge(db, lambda: clf)
    assert not FUERA & set(juego._target_codes(18, 60, random.Random(1)))
    foto_ctx = {"id": 1, "path": foto, "bbch_code": 87, "variety_name": "Meeker", "start_date": "2027-01-04"}
    assert 87 in juego._identify_payload(foto_ctx, random.Random(1))[1]["options"]
    for n in range(20):
        assert not FUERA & set(juego._identify_payload({**foto_ctx, "bbch_code": None}, random.Random(n))[1]["options"])


@pytest.mark.parametrize("crop", ["arandano", "cranberry"])
def test_los_otros_ofrecen_toda_su_escala(tmp_path, crop):
    crops.activate(crop)
    d = Database(str(tmp_path / "y.sqlite3"))
    assert not ph.NOT_OFFERED and d.offered_bbch() == d.list_bbch()
    d.close()
