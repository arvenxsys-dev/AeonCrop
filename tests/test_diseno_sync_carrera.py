"""Un guardado hecho mientras se sincroniza no se pierde (antes la sincronización reescribía el diseño con la copia
vieja y el ajuste con marcas GPS desaparecía «a veces»)."""
import json

import trial_design as T


class DriveLento:
    """Drive falso que, en el instante de subir, deja que la persona guarde otra cosa (la subida real tarda segundos)."""

    def __init__(self, durante_subida=None, antes_de_bajar=None):
        self.files, self.durante, self.antes = {}, durante_subida, antes_de_bajar

    def root_id(self):
        return "root"

    def _folder(self, name, parent):
        return "dir"

    def _call(self, method, url, body=None, ctype=None):
        if method == "GET":
            return {"files": [{"id": k, "name": k} for k in self.files]}
        b = body.decode("utf-8", "replace")
        meta = json.loads(b.split("\r\n\r\n")[1].split("\r\n--")[0])
        self.files[meta["name"]] = b.split("\r\n\r\n")[2].rsplit("\r\n--", 1)[0].encode()
        if self.durante:
            f, self.durante = self.durante, None
            f()
        return {"id": meta["name"]}

    def _download(self, fid):
        if self.antes:
            f, self.antes = self.antes, None
            f()
        return self.files[fid]


def test_guardar_durante_la_subida_no_se_pierde(tmp_path):
    st = T.DesignStore(str(tmp_path))
    d = st.save(T.new_design("Ensayo"))

    def guarda_ajuste():                                     # la persona termina de marcar mientras sube
        cur = st.get(d["uid"])
        cur["geo"] = {"lat": -36.5, "lon": -72.1, "bearing": 0, "side": 1}
        cur["gps"] = {"fit": {"rms": 1.0, "solved": ["posición"]}}
        st.save(cur)
    drive = DriveLento(durante_subida=guarda_ajuste)
    st.sync(drive)
    mio = st.get(d["uid"])
    assert mio["geo"] and mio["gps"]["fit"], "la sincronización pisó el ajuste guardado"
    st.sync(drive)                                           # la siguiente sincronización lo sube
    assert json.loads(drive.files[f"{d['uid']}.json"])["geo"]


def test_bajar_de_drive_no_pisa_un_guardado_mas_reciente(tmp_path):
    a, b = T.DesignStore(str(tmp_path / "a")), T.DesignStore(str(tmp_path / "b"))
    d = a.save(T.new_design("Ensayo"))
    drive = DriveLento()
    a.sync(drive)
    b.sync(drive)
    viejo = b.get(d["uid"])
    viejo["name"] = "Desde la web"
    b.save(viejo)
    b.sync(drive)                                            # en Drive queda la versión de la web

    def guarda_ajuste():
        cur = a.get(d["uid"])
        cur["geo"] = {"lat": -36.5, "lon": -72.1, "bearing": 0, "side": 1}
        a.save(cur)                                          # más nueva que lo que baja
    drive.antes = guarda_ajuste
    a.sync(drive)
    assert a.get(d["uid"])["geo"], "lo bajado de Drive pisó un guardado más reciente"


def test_guardar_sin_parar_mientras_se_sincroniza(tmp_path):
    """La persona guarda marca tras marca con la sincronización corriendo en otro hilo: siempre queda lo último."""
    import threading
    st = T.DesignStore(str(tmp_path))
    d = st.save(T.new_design("Ensayo"))
    drive, listo, fallas = DriveLento(), threading.Event(), []

    def sincroniza():
        try:
            while not listo.is_set():
                T.DesignStore(str(tmp_path)).sync(drive)     # cada pantalla abre el suyo
        except Exception as exc:  # noqa: BLE001
            fallas.append(exc)
    h = threading.Thread(target=sincroniza, daemon=True)
    h.start()
    try:
        for i in range(300):
            cur = st.get(d["uid"])
            assert cur["notes"] == (str(i - 1) if i else ""), "se perdió un guardado"
            cur["notes"] = str(i)
            st.save(cur)
    finally:
        listo.set()                                          # si algo falla, el hilo no queda andando
        h.join(20)
    assert not fallas and not h.is_alive()
    st.sync(drive)
    assert st.get(d["uid"])["notes"] == "299" == json.loads(drive.files[f"{d['uid']}.json"])["notes"]
