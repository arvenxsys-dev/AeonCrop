"""
calculadora_db.py
=================
Lo que guarda la Calculadora de rendimiento (calculadora.py), solo en este equipo:

* **Tara de envases y bandejas**: nombre y peso vacío de cada envase. Parte con los de
  calculadora.ENVASES una sola vez; lo que la persona quite no vuelve. «Sin envase» va siempre
  primero, no se guarda en la tabla y no se cambia ni se quita.
* **Historial de consultas**: cada cálculo que se guarda, con la fecha y hora de este equipo,
  los datos como se digitaron, una copia del envase y los resultados de ese momento. Cambiar la
  tara de un envase no altera lo ya guardado.

Base propia y separada («calculadora.sqlite3» en la raíz de datos: una para todos los cultivos y
predios). A propósito NO usa database.Database ni sync: no va a Drive, ni a la sincronización, ni
a la copia de seguridad.

Si el archivo está dañado se aparta con otro nombre (no se borra) y se empieza uno nuevo; si no se
puede abrir, se trabaja en memoria. En los dos casos `aviso` trae el texto para la persona.
Un dato que no sirve lanza calculadora.DatoInvalido; si no se pudo escribir, sqlite3.Error.
Puro Python (sin Kivy).
"""
from __future__ import annotations

import datetime as _dt
import json
import os
import sqlite3
import threading

import calculadora as C

DB_FILE = "calculadora.sqlite3"
SIN_ENVASE = C.ENVASES[0]
CAMPOS = ("nombre", "modo", "bruto", "unidad", "envase", "envases", "frutos", "peso_fruto", "plantas",
          "plantas_ha", "entre_hileras", "entre_plantas", "largo", "ancho")

TABLAS = ("""
CREATE TABLE IF NOT EXISTS tara_envases_bandejas (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre      TEXT NOT NULL,
    tara        REAL NOT NULL             -- g, un envase vacío
)""", """
CREATE TABLE IF NOT EXISTS historial_consultas (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    fecha       TEXT NOT NULL,            -- hora de este equipo: 2026-12-28T19:36:57
    datos       TEXT NOT NULL,            -- JSON: el cálculo como se digitó, con su envase
    resultados  TEXT NOT NULL             -- JSON: calculadora.RESULTADOS
)""")


class CalculadoraDB:
    def __init__(self, path: str):
        self.path, self.aviso = path, ""
        self._lock = threading.RLock()
        try:
            self.conn = self._abrir(path)
        except sqlite3.Error as exc:
            # Archivo dañado o que no es una base: DatabaseError a secas. Las subclases (ocupado,
            # sin permiso, disco lleno…) no dicen nada malo del archivo: ahí no se toca.
            self.conn = self._empezar_otro() if type(exc) is sqlite3.DatabaseError else None
        if self.conn is None:
            self.aviso = ("No se pudo abrir lo guardado en la calculadora: se puede usar, pero lo que "
                          "guarde ahora se pierde al cerrar la app.")
            self.conn = self._abrir(":memory:")

    @staticmethod
    def _abrir(path: str) -> sqlite3.Connection:
        conn = sqlite3.connect(path, timeout=5, check_same_thread=False, isolation_level=None)
        try:
            conn.row_factory = sqlite3.Row
            revision = conn.execute("PRAGMA quick_check(1)").fetchone()[0]
            if revision != "ok":
                raise sqlite3.DatabaseError(revision)
            conn.execute("BEGIN IMMEDIATE")
            for sql in TABLAS:
                conn.execute(sql)
            if conn.execute("PRAGMA user_version").fetchone()[0] == 0:       # primera vez
                conn.executemany("INSERT INTO tara_envases_bandejas(nombre, tara) VALUES (?,?)",
                                 [(e["nombre"], e["tara"]) for e in C.ENVASES if e is not SIN_ENVASE])
                conn.execute("PRAGMA user_version = 1")
            conn.execute("COMMIT")
        except BaseException:
            conn.close()                  # deshace lo que haya quedado a medias
            raise
        return conn

    def _empezar_otro(self) -> sqlite3.Connection | None:
        base, ext = os.path.splitext(self.path)
        n = 1
        while os.path.exists(f"{base}_danada{n}{ext}"):
            n += 1
        aparte = f"{base}_danada{n}{ext}"
        try:
            os.replace(self.path, aparte)
            for x in ("-journal", "-wal", "-shm"):       # son del archivo dañado, no del nuevo
                if os.path.exists(self.path + x):
                    os.replace(self.path + x, aparte + x)
            conn = self._abrir(self.path)
        except (OSError, sqlite3.Error):
            return None
        self.aviso = ("El archivo de la calculadora estaba dañado: se empezó uno nuevo y el anterior "
                      f"quedó aparte («{os.path.basename(aparte)}»).")
        return conn

    def close(self) -> None:
        self.conn.close()

    # ------------------------------------------------------------- tara de envases y bandejas
    def envases(self) -> list[dict]:
        """[{id, nombre, tara}]: «Sin envase» (id None) y luego los de la persona."""
        with self._lock:
            filas = self.conn.execute("SELECT id, nombre, tara FROM tara_envases_bandejas ORDER BY id").fetchall()
        return [{"id": None, **SIN_ENVASE}] + [dict(f) for f in filas]

    def agregar_envase(self, nombre: str, tara) -> dict:
        with self._lock:
            e = C.validar_envases(self.envases() + [{"nombre": nombre, "tara": tara}])[-1]
            cur = self.conn.execute("INSERT INTO tara_envases_bandejas(nombre, tara) VALUES (?,?)",
                                    (e["nombre"], e["tara"]))
            return {"id": cur.lastrowid, **e}

    def cambiar_envase(self, envase_id: int, nombre: str, tara) -> dict:
        with self._lock:
            otros = [e for e in self.envases() if e["id"] != envase_id]
            e = C.validar_envases(otros + [{"nombre": nombre, "tara": tara}])[-1]
            cur = self.conn.execute("UPDATE tara_envases_bandejas SET nombre=?, tara=? WHERE id=?",
                                    (e["nombre"], e["tara"], envase_id))
            if not cur.rowcount:
                raise C.DatoInvalido("Ese envase no se puede cambiar o ya no está en la lista")
            return {"id": envase_id, **e}

    def quitar_envase(self, envase_id: int) -> None:
        with self._lock:
            self.conn.execute("DELETE FROM tara_envases_bandejas WHERE id=?", (envase_id,))

    # ------------------------------------------------------------- historial de consultas
    def guardar(self, calculo: dict, ahora: _dt.datetime | None = None) -> int:
        """Guarda el cálculo y devuelve su id. Sin resultado no se guarda: DatoInvalido."""
        r = C.calcular(calculo)
        if not r["ok"]:
            raise C.DatoInvalido(r["mensaje"])
        datos = {k: calculo[k] for k in CAMPOS if calculo.get(k) is not None}
        if r["bruto_g"] is None:
            datos.pop("envase", None)     # frutos contados: no hubo envase que descontar
        elif datos.get("envase"):
            datos["envase"] = C.validar_envase(datos["envase"])
        fecha = (ahora or _dt.datetime.now()).isoformat(timespec="seconds")
        with self._lock:
            return self.conn.execute(
                "INSERT INTO historial_consultas(fecha, datos, resultados) VALUES (?,?,?)",
                (fecha, json.dumps(datos, ensure_ascii=False),
                 json.dumps({k: r[k] for k in C.RESULTADOS}))).lastrowid

    @staticmethod
    def _fila(f: sqlite3.Row) -> dict:
        return {"id": f["id"], "fecha": f["fecha"], "datos": json.loads(f["datos"]),
                "resultados": json.loads(f["resultados"])}

    def historial(self) -> list[dict]:
        """[{id, fecha, datos, resultados}], del último guardado al primero (por orden de
        guardado: cambiar la hora del equipo no lo desordena)."""
        with self._lock:
            filas = self.conn.execute("SELECT * FROM historial_consultas ORDER BY id DESC").fetchall()
        return [self._fila(f) for f in filas]

    def consulta(self, consulta_id: int) -> dict | None:
        """Una consulta; sus «datos» sirven tal cual para llenar de nuevo la calculadora."""
        with self._lock:
            f = self.conn.execute("SELECT * FROM historial_consultas WHERE id=?", (consulta_id,)).fetchone()
        return self._fila(f) if f else None

    def borrar(self, consulta_id: int) -> None:
        with self._lock:
            self.conn.execute("DELETE FROM historial_consultas WHERE id=?", (consulta_id,))


# ====================================================================== texto
def fecha_texto(fecha: str) -> str:
    """«2026-12-28T19:36:57» → «28-12-2026 19:36»."""
    return f"{_dt.datetime.fromisoformat(fecha):%d-%m-%Y %H:%M}"


def texto(consulta: dict) -> str:
    """calculadora.texto() con la fecha y hora en la segunda línea."""
    titulo, _, resto = C.texto(consulta["datos"]).partition("\n")
    return f"{titulo}\n{fecha_texto(consulta['fecha'])}\n{resto}"


def texto_historial(consultas: list[dict]) -> str:
    return "\n\n".join(texto(x) for x in consultas)


# ====================================================================== abrir
_OPEN: dict = {}


def open_db(base_dir: str | None = None) -> CalculadoraDB:
    """La base de este equipo (una sola conexión), en platform_utils.get_base_dir()."""
    if base_dir is None:
        from platform_utils import get_base_dir
        base_dir = get_base_dir()
    path = os.path.join(os.path.abspath(base_dir), DB_FILE)
    if path not in _OPEN:
        _OPEN[path] = CalculadoraDB(path)
    return _OPEN[path]
