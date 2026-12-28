"""Base interna de la calculadora: tara de envases y bandejas, e historial de consultas."""
import datetime as dt
import json
import os
import sqlite3
import zipfile

import pytest

import calculadora as C
import calculadora_db as D
from tests.test_calculadora import CASOS
from tests.test_core import FakeDrive, _device

PESADA = {"nombre": "Hilera 5", "modo": "planta", "bruto": "8,63", "unidad": "kg", "envases": "2",
          "envase": {"id": 2, "nombre": "Clamshell sushi", "tara": 28}, "plantas": "51", "plantas_ha": "4666"}


@pytest.fixture
def ruta(tmp_path):
    return str(tmp_path / D.DB_FILE)


@pytest.fixture
def abrir(ruta):
    """Abre la base cerrando la anterior, como al cerrar y volver a abrir la app."""
    abiertas = []

    def go():
        while abiertas:
            abiertas.pop().close()
        abiertas.append(D.CalculadoraDB(ruta))
        return abiertas[-1]
    yield go
    while abiertas:
        abiertas.pop().close()


def _nombres(db):
    return [e["nombre"] for e in db.envases()]


def _id(db, nombre):
    return next(e["id"] for e in db.envases() if e["nombre"] == nombre)


def test_envases_siguen_y_el_quitado_no_vuelve(abrir):
    db = abrir()
    assert [{k: e[k] for k in ("nombre", "tara")} for e in db.envases()] == C.ENVASES and not db.aviso
    db.quitar_envase(_id(db, "Bandeja pollo"))
    nuevo = db.agregar_envase(" Caja  roja ", "120,5")
    assert nuevo["nombre"] == "Caja roja" and nuevo["tara"] == 120.5
    db.cambiar_envase(_id(db, "Bandeja negra"), "Bandeja negra", "36")
    antes = db.envases()
    db = abrir()
    assert db.envases() == antes
    assert _nombres(db) == ["Sin envase", "Bandejón amarillo", "Clamshell sushi", "Bandeja negra", "Caja roja"]
    for e in db.envases():
        db.quitar_envase(e["id"])
    assert _nombres(abrir()) == ["Sin envase"]       # ni siquiera quitándolos todos reaparecen


def test_envases_malos_no_cambian_la_lista(abrir):
    db = abrir()
    antes = db.envases()
    for nombre, tara in (("", 1), ("Caja", ""), ("Caja", "-1"), ("bandeja NEGRA", 1), ("sin envase", 1)):
        with pytest.raises(C.DatoInvalido):
            db.agregar_envase(nombre, tara)
    with pytest.raises(C.DatoInvalido):
        db.cambiar_envase(_id(db, "Bandeja negra"), "Bandeja pollo", 1)
    for no_esta in (None, 999):                      # None = «Sin envase»
        with pytest.raises(C.DatoInvalido):
            db.cambiar_envase(no_esta, "Otro", 1)
    assert db.envases() == antes


def test_historial_sigue_al_reabrir_y_no_cambia_con_la_tara(abrir):
    db = abrir()
    i = db.guardar(PESADA, dt.datetime(2026, 12, 28, 9, 5, 7))
    antes = db.consulta(i)
    assert antes["fecha"] == "2026-12-28T09:05:07"
    assert antes["datos"] == {**PESADA, "envase": {"nombre": "Clamshell sushi", "tara": 28}}
    assert antes["resultados"]["neto_g"] == 8574 and set(antes["resultados"]) == set(C.RESULTADOS)
    db.cambiar_envase(_id(db, "Clamshell sushi"), "Clamshell sushi", 500)
    db.quitar_envase(_id(db, "Clamshell sushi"))
    db = abrir()
    assert db.historial() == [antes]
    r = C.calcular(antes["datos"])                   # «usar de nuevo» da lo mismo
    assert {k: r[k] for k in C.RESULTADOS} == antes["resultados"]


def test_historial_orden_fecha_y_borrar(abrir):
    db = abrir()
    # la segunda se guardó con la hora del equipo atrasada: igual es la más nueva
    a = db.guardar({**PESADA, "nombre": "A"}, dt.datetime(2026, 12, 28, 10, 0))
    b = db.guardar({**PESADA, "nombre": "B"}, dt.datetime(2026, 12, 28, 9, 0))
    t0 = dt.datetime.now().replace(microsecond=0)
    c = db.guardar({**PESADA, "nombre": "C"})
    assert t0 <= dt.datetime.fromisoformat(db.consulta(c)["fecha"]) <= dt.datetime.now()
    assert [x["id"] for x in db.historial()] == [c, b, a]
    db.borrar(c)
    assert db.consulta(c) is None
    assert db.guardar(PESADA) > c                    # un id borrado no se reutiliza
    assert [x["datos"]["nombre"] for x in abrir().historial()] == ["Hilera 5", "B", "A"]


def test_sin_resultado_no_se_guarda(abrir):
    db = abrir()
    with pytest.raises(C.DatoInvalido) as e:
        db.guardar({**PESADA, "plantas": "0"})
    assert str(e.value) == "Número de plantas: debe ser mayor que 0" and db.historial() == []


def test_frutos_contados_van_sin_envase(abrir):
    db = abrir()
    i = db.guardar({"modo": "planta", "frutos": "100", "peso_fruto": "3,5", "plantas": "1",
                    "envase": {"nombre": "Caja", "tara": 720}})
    assert "envase" not in db.consulta(i)["datos"]


def test_textos_con_fecha(abrir):
    db = abrir()
    db.guardar(PESADA, dt.datetime(2026, 12, 28, 9, 5))
    db.guardar({"modo": "superficie", "bruto": "2400", "largo": "2", "ancho": "3"}, dt.datetime(2026, 12, 29, 18, 30))
    nueva, vieja = db.historial()
    assert D.texto(nueva) == ("Cálculo · Por superficie\n29-12-2026 18:30\nPeso neto: 2.400 g\n"
                              "Superficie: 6 m² (2 m × 3 m)\n400 g/m²\n4.000 kg/ha\n4 t/ha")
    assert D.texto(vieja).startswith("Hilera 5 · Por planta\n28-12-2026 09:05\nPeso neto: 8.574 g (bruto")
    assert D.texto_historial([nueva, vieja]) == D.texto(nueva) + "\n\n" + D.texto(vieja)
    assert D.texto_historial([]) == ""


@pytest.mark.parametrize("caso", CASOS["textos_con_fecha"])
def test_textos_con_fecha_iguales_a_la_web(caso):
    assert D.texto({"fecha": caso["fecha"], "datos": caso["entra"]}) == caso["texto"]


def test_archivo_danado_se_aparta_sin_borrarlo(abrir, ruta):
    for n in (1, 2):                                 # la segunda vez no pisa la primera
        basura = b"esto no es una base " * 200 + bytes([n])
        with open(ruta, "wb") as f:
            f.write(basura)
        with open(ruta + "-journal", "wb") as f:
            f.write(b"resto")
        db = abrir()
        assert f"calculadora_danada{n}.sqlite3" in db.aviso
        with open(ruta.replace(".sqlite3", f"_danada{n}.sqlite3"), "rb") as f:
            assert f.read() == basura
        db.guardar(PESADA)
        db = abrir()
        assert len(db.historial()) == 1 and not db.aviso


def test_base_danada_por_dentro(abrir, ruta):
    db = abrir()
    for _ in range(200):
        db.guardar(PESADA)
    db.close()
    with open(ruta, "r+b") as f:                     # el encabezado queda sano
        f.seek(8192)
        f.write(b"\xff" * 8192)
    db = abrir()
    assert "dañado" in db.aviso and db.historial() == []


def test_si_no_se_puede_abrir_trabaja_en_memoria(abrir, ruta):
    os.makedirs(ruta)                                # no es un archivo: no se toca
    db = abrir()
    assert "se pierde" in db.aviso and len(db.envases()) == len(C.ENVASES)
    assert db.guardar(PESADA) and os.path.isdir(ruta)


def test_base_ocupada_no_se_da_por_danada(ruta, monkeypatch):
    D.CalculadoraDB(ruta).close()
    otra = sqlite3.connect(ruta, isolation_level=None)
    otra.execute("BEGIN EXCLUSIVE")
    real = sqlite3.connect
    monkeypatch.setattr(sqlite3, "connect", lambda p, **kw: real(p, **{**kw, "timeout": 0}))
    db = D.CalculadoraDB(ruta)
    assert "se pierde" in db.aviso
    db.close()
    otra.close()
    assert os.listdir(os.path.dirname(ruta)) == [D.DB_FILE]


def test_una_sola_para_todos_los_cultivos():
    import crops
    from platform_utils import get_base_dir
    db = D.open_db()
    crops.activate("arandano")
    assert D.open_db() is db and db.path == os.path.join(os.path.abspath(get_base_dir()), D.DB_FILE)


@pytest.mark.parametrize("danada", [False, True])
def test_no_va_a_drive_ni_a_las_copias(tmp_path, monkeypatch, danada):
    """Sincronización, respaldo diario y copia de seguridad completa: ni la toman ni fallan por ella."""
    from data_transfer import full_backup
    from drive_backup import DriveBackup
    fake = FakeDrive()
    sync, wss, open_db, data = _device(tmp_path, "cel", fake)
    monkeypatch.setenv("AEONCROP_DATA", data)
    ruta = os.path.join(data, D.DB_FILE)
    marca = "MARCA-CALCULADORA"
    if danada:
        with open(ruta, "wb") as f:
            f.write(marca.encode() * 100)
    else:
        D.open_db(data).guardar({**PESADA, "nombre": marca})
        tablas = {r[0] for r in sqlite3.connect(ruta).execute("SELECT name FROM sqlite_master")}
        assert not any(t.startswith("sync") or t == "drive_queue" for t in tablas)
    with open(ruta, "rb") as f:
        antes = f.read()
    assert marca.encode() in antes
    nv = open_db(wss.by_code("NV"))
    nv.add_variety("Variedad de prueba")
    assert sync.run()["sent"] > 0
    copia = DriveBackup(nv, authorizer=None, transport=fake, metered=lambda: False).backup_database(force=True)
    with zipfile.ZipFile(full_backup(nv, str(tmp_path), workspaces=wss)) as z:
        assert not any("calculadora" in n for n in z.namelist())
        assert not any(marca.encode() in z.read(n) for n in z.namelist())
    with open(copia, "rb") as f:
        assert marca.encode() not in f.read()
    cola = nv.query("SELECT * FROM drive_queue") + wss.shared.query("SELECT * FROM drive_queue")
    assert "calculadora" not in json.dumps([dict(r) for r in cola], default=str)
    assert fake.files and not any("calculadora" in x["name"] or marca.encode() in (x["data"] or b"")
                                  for x in fake.files.values())
    with open(ruta, "rb") as f:
        assert f.read() == antes
