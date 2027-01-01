"""Lo anotado mientras sube un paquete no se pierde (sync.mark_exported).

La hora de sync_dirty tiene milésimas: un cambio en la misma milésima que el último del paquete,
o con el reloj atrasado (el teléfono ajustó la hora), no puede darse por enviado."""
import datetime as dt
import os

import sync
from database import Database


def _par(tmp_path):
    a_dir, b_dir = str(tmp_path / "cel"), str(tmp_path / "pc")
    a = Database(os.path.join(a_dir, "AM.sqlite3"), code="AM")
    b = Database(os.path.join(b_dir, "AM.sqlite3"), code="AM")
    v = a.list_varieties()[0]["id"]
    w = a.week_for_date(dt.date(2026, 11, 9))
    o = a.get_or_create_observation(v, w["id"])["id"]
    a.update_observation(o, bbch_code=61)
    return a, b, a_dir, b_dir, o


def _uid(db, o):
    return db.query_one("SELECT uid FROM observations WHERE id=?", (o,))["uid"]


def _envia(a, b, a_dir, b_dir):
    bundle = sync.loads(sync.dumps(sync.export_changes(a, a_dir)))
    sync.apply_changes(b, bundle, b_dir, week_for_date=b.week_for_date)
    sync.mark_exported(a, bundle)
    return bundle


def _sube_con(a, a_dir, durante, ts):
    """Exporta, hace `durante` (como si fuera mientras sube) y deja su marca con la hora `ts`
    (función de la hora `upto` del paquete); después marca el paquete como enviado."""
    bundle = sync.loads(sync.dumps(sync.export_changes(a, a_dir)))
    durante()
    a.execute("UPDATE sync_dirty SET ts=? WHERE entity='observations'", (ts(bundle["upto"]),))
    sync.mark_exported(a, bundle)
    return bundle


def _bbch(db, uid):
    r = db.query_one("SELECT bbch_code, notes FROM observations WHERE uid=?", (uid,))
    return r and (r["bbch_code"], r["notes"])


def test_misma_milesima(tmp_path):
    a, b, a_dir, b_dir, o = _par(tmp_path)
    sync.apply_changes(b, _sube_con(a, a_dir, lambda: a.update_observation(o, bbch_code=65, notes="durante"),
                                    lambda upto: upto), b_dir, week_for_date=b.week_for_date)
    _envia(a, b, a_dir, b_dir)
    assert _bbch(b, _uid(a, o)) == (65, "durante")


def test_reloj_que_retrocede(tmp_path):
    a, b, a_dir, b_dir, o = _par(tmp_path)
    atras = lambda upto: (dt.datetime.fromisoformat(upto) - dt.timedelta(minutes=5)).isoformat(timespec="milliseconds")  # noqa: E731
    sync.apply_changes(b, _sube_con(a, a_dir, lambda: a.update_observation(o, bbch_code=65, notes="durante"), atras),
                       b_dir, week_for_date=b.week_for_date)
    _envia(a, b, a_dir, b_dir)
    assert _bbch(b, _uid(a, o)) == (65, "durante")


def test_borrado_durante_la_subida(tmp_path):
    a, b, a_dir, b_dir, o = _par(tmp_path)
    uid = _uid(a, o)
    sync.apply_changes(b, _sube_con(a, a_dir, lambda: a.execute("DELETE FROM observations WHERE id=?", (o,)),
                                    lambda upto: upto), b_dir, week_for_date=b.week_for_date)
    assert _bbch(b, uid) == (61, "")                       # llegó lo de antes de borrar
    _envia(a, b, a_dir, b_dir)
    assert _bbch(b, uid) is None                           # y después el borrado


def test_lo_enviado_sin_cambios_deja_de_estar_pendiente(tmp_path):
    a, b, a_dir, b_dir, o = _par(tmp_path)
    _envia(a, b, a_dir, b_dir)
    assert a.query("SELECT * FROM sync_dirty") == []
    assert sync.export_changes(a, a_dir)["changes"] == []


def test_version_anterior_y_nueva(tmp_path):
    """El paquete no cambia de forma: un teléfono con la versión anterior lo lee igual, y si un
    cambio se reenvía (quedó pendiente por precaución), aplicarlo dos veces da lo mismo."""
    a, b, a_dir, b_dir, o = _par(tmp_path)
    bundle = sync.export_changes(a, a_dir)
    assert bundle["format"] == sync.FORMAT == 1
    assert set(bundle) == {"format", "device", "workspace", "created", "upto", "changes", "settings"}
    ch = [c for c in bundle["changes"] if c["entity"] == "observations"][0]
    assert set(ch) == {"entity", "uid", "ts", "deleted", "data"}
    for _ in range(2):
        sync.apply_changes(b, sync.loads(sync.dumps(bundle)), b_dir, week_for_date=b.week_for_date)
    assert _bbch(b, _uid(a, o)) == (61, "")
    assert b.query_one("SELECT COUNT(*) AS n FROM observations WHERE uid=?", (_uid(a, o),))["n"] == 1
    # el otro equipo cambia después; el reenvío de lo viejo no lo pisa si allá es más nuevo
    b.update_observation(b.query_one("SELECT id FROM observations WHERE uid=?", (_uid(a, o),))["id"], bbch_code=71)
    sync.apply_changes(b, sync.loads(sync.dumps(bundle)), b_dir, week_for_date=b.week_for_date)
    assert _bbch(b, _uid(a, o))[0] == 71


def test_dos_sincronizaciones_sin_cambios_no_dejan_pendientes(tmp_path):
    """Nada queda reenviándose para siempre: con registros en todas las tablas que se pueda
    (fotos con su ruta incluidas) y todo pendiente, dos sincronizaciones por Drive vacían
    sync_dirty y la tercera no manda nada."""
    import rendimiento as R
    from tests.test_core import FakeDrive, _device
    R._OPEN.clear()
    fake = FakeDrive()
    cel, ws, open_db, data = _device(tmp_path, "cel", fake)
    db = open_db(ws.by_code("NV"))
    v = db.list_varieties()[0]["id"]
    w = db.week_for_date(dt.date(2026, 11, 9))
    o = db.get_or_create_observation(v, w["id"])["id"]
    db.update_observation(o, bbch_code=65, notes="flor")
    foto = os.path.join(data, "photos", "T2026", "S10", "f.jpg")
    os.makedirs(os.path.dirname(foto), exist_ok=True)
    open(foto, "wb").write(b"jpg")
    db.add_photo(o, "detail", foto)
    m = db.add_measure("Calibre", "table", ["mm"])
    db.add_entry(m, w["id"], v)
    r = R.open_db(data, "frambuesa")
    r.new_set({"kind": "predio", "name": "San José", "code": "SJ"}, "Meeker", "2026-11-09", fruit_g=4.0)
    bases = [db, r]
    for b in bases:
        sync.mark_all(b)
    con = {t for b in bases for t in sync.TABLES
           if b.query(f"SELECT name FROM sqlite_master WHERE type='table' AND name='{t}'")
           and b.query_one(f"SELECT COUNT(*) AS n FROM {t}")["n"]}
    assert {"varieties", "sampling_weeks", "observations", "photos", "measures", "measure_entries",
            "yield_sets"} <= con
    cel.run()
    cel.run()
    for b in bases:
        assert b.query("SELECT entity, uid FROM sync_dirty") == []
    assert cel.run()["sent"] == 0
    R._OPEN.clear()
