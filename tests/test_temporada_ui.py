"""Temporada libre en las pantallas: mover el inicio y registrar en la semana de la fecha."""
import datetime as dt
import glob
import os
import re
from types import SimpleNamespace

import pytest

import crops
import phenology as ph
import temporada as T
from database import Database

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


@pytest.fixture
def cran(tmp_path):
    crops.activate("cranberry")
    db = Database(str(tmp_path / "c.sqlite3"))
    yield db
    db.close()
    crops.activate("frambuesa")


@pytest.mark.parametrize("day", [dt.date(2027, 4, 12), dt.date(2027, 5, 17), dt.date(2027, 6, 21)])
def test_registrar_en_cranberry_en_otono_crea_la_semana_de_la_fecha(cran, day):
    v = cran.list_varieties()[0]["id"]
    week = cran.current_week(day)                      # como al abrir la app ese día
    obs = cran.get_or_create_observation(v, week["id"])
    cran.update_observation(obs["id"], bbch_code=89)
    first = dt.date.fromisoformat(week["start_date"][:10])
    assert first <= day <= first + dt.timedelta(days=6)
    saved = cran.query_one("SELECT * FROM sampling_weeks WHERE id=?", (week["id"],))
    assert saved["season"] == ph.season_of(day) == 2027            # lo guardado: como siempre
    assert saved["week_number"] == ph.week_number_for(day, cran.season_start(2027))
    seen = cran.season_for(day)
    assert week["season"] == seen and cran.season_window(seen)[0] <= day
    assert [o["week_id"] for o in cran.variety_timeline(v, seen)] == [week["id"]]
    assert cran.week_for_date(day, seen)["id"] == week["id"]       # aunque se pase la visible


def test_las_pantallas_no_calculan_la_temporada_por_su_cuenta():
    for p in glob.glob(os.path.join(ROOT, "ui", "*.py")) + glob.glob(os.path.join(ROOT, "ui", "kv", "*.kv")):
        src = open(p, encoding="utf-8").read()
        assert not re.search(r"\bph_?\.season_of\(", src), p
        assert not re.search("1 de septiembre|1 de abril|31 de marzo|abril-marzo|base 5 °C", src), p


# ------------------------------------------------------------------ con pantalla
def _screen_or_skip():
    pytest.importorskip("kivymd")
    if os.name == "posix" and not os.environ.get("DISPLAY"):
        pytest.skip("necesita una pantalla (xvfb-run)")
    from ui import settings_ui
    return settings_ui


def test_mover_el_inicio_y_volver(tmp_path, monkeypatch):
    U = _screen_or_skip()
    db = Database(str(tmp_path / "f.sqlite3"))
    start = db.season_window(2027)[0]                 # el sugerido del cultivo, sea cual sea
    week = db.week_for_date(start + dt.timedelta(days=9))
    assert week["season"] == 2027
    said = []
    a = SimpleNamespace(db=db, week=week, season=week["season"], home=None, toast=said.append)
    monkeypatch.setattr(U, "app", lambda: a)
    tab = SimpleNamespace(refresh=lambda: None)
    before = db.query("SELECT * FROM sampling_weeks ORDER BY id")
    U.SettingsTab._set_mark(tab, 2027, dt.date(2026, 5, 1))        # otro año: explica y no cambia nada
    assert "2027" in said[-1] and not T.marks(db)
    U.SettingsTab._set_mark(tab, 2027, start + dt.timedelta(days=35))
    assert a.week["id"] == week["id"] and a.season == 2026 and "2026-2027" in said[-1]
    U.SettingsTab._set_mark(tab, 2027, None)
    assert a.season == 2027 and not T.marks(db) and a.week["id"] == week["id"]
    assert db.query("SELECT * FROM sampling_weeks ORDER BY id") == before
    db.close()


def test_datos_por_anio_solo_con_confirmacion(cran, monkeypatch):
    U = _screen_or_skip()
    v = cran.list_varieties()[0]["id"]
    cran.save_metrics(v, 2027, laterals=9)
    cran.execute("UPDATE variety_metrics SET updated_at='2027-04-20T10:00:00' WHERE season=2027")
    asked, said, done = [], [], []
    monkeypatch.setattr(U, "app", lambda: SimpleNamespace(db=cran, season=2026, toast=said.append))
    monkeypatch.setattr(U, "confirm", lambda title, text, actions: asked.append((text, actions)))
    U.annual_dialog(v, lambda: done.append(1))
    assert asked[0][0].startswith("1 dato de la ficha escrito en abril está en la temporada siguiente") and cran.get_metrics(v, 2027)["laterals"] == 9     # aún nada
    dict(asked[0][1])["PASAR"]()
    assert done and cran.get_metrics(v, 2026)["laterals"] == 9 and not T.annual_pending(cran, 2026, v)
    U.annual_dialog(v)
    assert len(asked) == 1                               # sin pendientes no pregunta


def test_el_texto_de_dias_grado_sigue_al_cultivo(monkeypatch):
    _screen_or_skip()
    from ui import reports_ui
    import degree_days as gd
    ids = SimpleNamespace(gdd_item=SimpleNamespace(desc=""), gdd_predio_btn=SimpleNamespace(opacity=1, disabled=False, text=""),
                          gdd_info=SimpleNamespace(text=""))
    tab = SimpleNamespace(ids=ids)
    monkeypatch.setattr(reports_ui, "app", lambda: SimpleNamespace(workspace={}))
    from ui import degree_days_ui
    monkeypatch.setattr(degree_days_ui, "predio_of", lambda ws: None)
    out = {}
    for crop in ("frambuesa", "cranberry"):
        crops.activate(crop)
        reports_ui.ReportsTab._gdd_label(tab)
        out[crop] = ids.gdd_item.desc
        assert gd.tbase_txt() in out[crop] and gd.start_txt() in out[crop]
    crops.activate("frambuesa")
    assert "provisional" in out["cranberry"] and "provisional" not in out["frambuesa"]


def test_descartar_el_aviso_no_mueve_nada_y_no_vuelve(cran, monkeypatch):
    U = _screen_or_skip()
    import platform_utils
    platform_utils.reset_global_cache()
    crops.activate("cranberry")
    v1, v2 = (x["id"] for x in cran.list_varieties()[:2])

    def escribir(v):
        cran.save_metrics(v, 2027, laterals=9)
        cran.execute("UPDATE variety_metrics SET updated_at='2027-05-20T10:00:00' WHERE season=2027 AND variety_id=?", (v,))
    escribir(v1)
    asked = []
    monkeypatch.setattr(U, "app", lambda: SimpleNamespace(db=cran, season=2026, toast=lambda t: None))
    monkeypatch.setattr(U, "confirm", lambda title, text, actions: asked.append(dict(actions)))
    U.annual_dialog(v1)
    asked[0]["DEJAR AHÍ"]()
    platform_utils.reset_global_cache()                  # como al cerrar y abrir la app
    crops.activate("cranberry")
    assert U.annual_items(cran, 2026) == [] and cran.get_metrics(v1, 2027)["laterals"] == 9
    escribir(v2)                                         # un dato nuevo sí avisa, y pasa solo ese
    U.annual_dialog(None)
    asked[1]["PASAR"]()
    assert cran.get_metrics(v2, 2026)["laterals"] == 9 and cran.get_metrics(v1, 2027)["laterals"] == 9
