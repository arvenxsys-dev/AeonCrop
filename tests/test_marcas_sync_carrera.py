"""Marcas de IA+ (training_labels.LabelStore): una caja marcada mientras se sincroniza no se pierde
(= tests/test_diseno_sync_carrera.py y tests/test_cosecha_sync_carrera.py)."""
import json
import threading

import training_labels as TL


class DriveSyncFalso:
    """Lo que LabelStore.sync usa de sync_drive.DriveSync, con ganchos para «marcar» a mitad de camino."""

    def __init__(self):
        self.files = {}
        self.al_bajar = self.al_subir = None
        self.drive = self

    def root_id(self):
        return "root"

    def _folder(self, name, parent):
        return "dir"

    def _list(self, folder):
        return [{"id": k, "name": k} for k in self.files]

    def _get(self, fid):
        if self.al_bajar:
            f, self.al_bajar = self.al_bajar, None
            f()
        return self.files[fid]

    def _put(self, folder, name, body, fid=None):
        self.files[name] = body
        if self.al_subir:
            f, self.al_subir = self.al_subir, None
            f()


def _caja(st, nombre):
    st.put(nombre, {"w": 100, "h": 100, "boxes": [{"c": "flor", "x": .1, "y": .1, "w": .1, "h": .1}]})


def _en_drive(drive):
    return set(json.loads(drive.files[TL.DRIVE_FILE].decode("utf-8"))["photos"])


def test_caja_marcada_mientras_sube(tmp_path):
    st, drive = TL.LabelStore(str(tmp_path)), DriveSyncFalso()
    _caja(st, "a.jpg")
    drive.al_subir = lambda: _caja(st, "b.jpg")
    st.sync(drive)
    assert "b.jpg" in TL.LabelStore(str(tmp_path)).data["photos"]       # quedó en el teléfono
    st.sync(drive)                                                       # y sube en la siguiente
    assert _en_drive(drive) == {"a.jpg", "b.jpg"}, "la caja marcada durante la subida nunca subió"


def test_caja_marcada_mientras_baja(tmp_path):
    st, drive = TL.LabelStore(str(tmp_path)), DriveSyncFalso()
    _caja(st, "a.jpg")
    st.sync(drive)
    drive.al_bajar = lambda: _caja(st, "b.jpg")
    st.sync(drive)
    st.sync(drive)
    assert _en_drive(drive) == {"a.jpg", "b.jpg"}


def test_cajas_seguidas_con_la_sincronizacion_corriendo(tmp_path):
    st, drive = TL.LabelStore(str(tmp_path)), DriveSyncFalso()
    listo, fallas = threading.Event(), []

    def sincroniza():
        try:
            while not listo.is_set():
                st.sync(drive)
        except Exception as exc:  # noqa: BLE001
            fallas.append(exc)
    h = threading.Thread(target=sincroniza, daemon=True)
    h.start()
    try:
        for i in range(300):
            _caja(st, f"{i}.jpg")
    finally:
        listo.set()
        h.join(20)
    st.sync(drive)
    assert not fallas and not h.is_alive(), fallas
    assert _en_drive(drive) == {f"{i}.jpg" for i in range(300)}
    assert set(TL.LabelStore(str(tmp_path)).data["photos"]) == {f"{i}.jpg" for i in range(300)}


# ------------------------------------------------------------------ bases SQLite (sync.py)
def _drive_con_gancho():
    from tests.test_core import FakeDrive

    class Gancho(FakeDrive):
        """Al subir un paquete de cambios (.json) deja que la persona anote algo."""
        durante = None

        def __call__(self, method, url, headers, body):
            out = super().__call__(method, url, headers, body)
            if self.durante and method in ("POST", "PATCH") and body and b".json" in body[:600]:
                f, self.durante = self.durante, None
                f()
            return out
    return Gancho()


def test_base_sqlite_cambio_durante_la_subida(tmp_path):
    """Rendimiento (y la base principal, que usa el mismo sync.py): lo anotado mientras sube el
    paquete queda pendiente y llega en la sincronización siguiente."""
    import rendimiento as R
    from tests.test_core import _device
    R._OPEN.clear()
    fake = _drive_con_gancho()
    cel, _c, copen, cdir = _device(tmp_path, "cel", fake)
    pc, _p, popen, pdir = _device(tmp_path, "pc", fake)
    d = R.open_db(cdir, "frambuesa")
    sid = d.new_set({"kind": "predio", "name": "San José", "code": "SJ"}, "Meeker", "2026-11-09", fruit_g=4.0)
    fake.durante = lambda: d.update_set(sid, fruit_g=6.5, notes="anotado durante la subida")
    cel.run()
    assert fake.durante is None                                     # se anotó durante la subida
    nv = copen(_c.by_code("NV"))
    v = nv.list_varieties()[0]["id"]
    import datetime as dt
    w = nv.week_for_date(dt.date(2026, 11, 9))
    o = nv.get_or_create_observation(v, w["id"])["id"]
    fake.durante = lambda: nv.update_observation(o, bbch_code=65, notes="durante")
    nv.update_observation(o, bbch_code=61)
    cel.run()
    assert fake.durante is None
    cel.run()
    pc.run(manual=True)
    p = R.open_db(pdir, "frambuesa").sets()[0]
    assert (p["fruit_g"], p["notes"]) == (6.5, "anotado durante la subida")
    pnv = popen(_p.by_code("NV"))
    uid = nv.query_one("SELECT uid FROM observations WHERE id=?", (o,))["uid"]
    assert pnv.query_one("SELECT bbch_code, notes FROM observations WHERE uid=?", (uid,)) == {"bbch_code": 65,
                                                                                            "notes": "durante"}
    R._OPEN.clear()
