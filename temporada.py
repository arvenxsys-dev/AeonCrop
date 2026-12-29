"""
temporada.py
============
Temporada libre: la temporada es un MARCADOR de inicio que agrupa por fecha lo ya anotado; no
limita nada ni se guarda en los registros.

* La temporada N va del marcador de N al de N + 1 (por semanas completas, desde el lunes). El
  marcador sugerido es el del cultivo (crops.Growth.season_start); la persona puede moverlo a
  cualquier día del año N, por ensayo o predio: ajuste «trial_season_start:N», que viaja con la
  sincronización como los demás «trial_…» (una versión anterior lo guarda y no lo usa).
* En la base nada cambia: sampling_weeks sigue con su temporada INTERNA (abril-marzo) y su
  número. Al leer (`rows`), «season» pasa a ser la temporada visible y «week_number» sigue
  corrido desde la misma referencia (la semana del 12 de abril es la 55, no la 3): así los
  informes que cruzan abril quedan en orden. Al guardar se usa siempre la interna.
* Con inicio en abril y sin marcadores movidos (hoy, ningún cultivo) (`free` False) las dos son la misma y las
  consultas son las de siempre.

Las usa database.Database; `db` es la base del ensayo o predio. Puro Python (sin Kivy).
"""
from __future__ import annotations

import datetime as _dt

import phenology as ph

KEY = "trial_season_start:"


def _crop_start(db) -> tuple:
    import crops
    return (crops.get(db.seed_crop) if db.seed_crop else crops.current()).growth.season_start


def marks(db) -> dict[int, _dt.date]:
    """Marcadores movidos por la persona: {temporada: fecha}. Los que no sirven se ignoran."""
    out = {}
    for r in db.query("SELECT key FROM settings WHERE key LIKE ?", (KEY + "%",)):
        try:
            season = int(r["key"][len(KEY):])
            day = _dt.date.fromisoformat(db.get_setting(r["key"]))
        except (TypeError, ValueError):
            continue
        if day.year == season:
            out[season] = day
    return out


class Calendar:
    """Los marcadores de una base, leídos una vez."""

    def __init__(self, db):
        self.range = getattr(db, "date_range", None)       # ver by_dates
        self.month_day, self.marks = _crop_start(db), marks(db)
        self.free = bool(self.range or self.marks) or tuple(self.month_day) != (ph.SEASON_MONTH, 1)

    def start(self, season: int) -> _dt.date:
        return self.marks.get(season) or _dt.date(season, *self.month_day)

    def monday(self, season: int) -> _dt.date:
        if self.range:
            first, last = self.range
            d = first if season <= first.year else last + _dt.timedelta(days=7)
            return d - _dt.timedelta(days=d.weekday())
        d = self.start(season)
        return d - _dt.timedelta(days=d.weekday())

    def season_for(self, day: _dt.date) -> int:
        """Se decide por el lunes de la semana: una semana nunca queda partida."""
        if self.range:
            return self.range[0].year
        monday = day - _dt.timedelta(days=day.weekday())
        season = monday.year + 1
        while monday < self.monday(season):
            season -= 1
        return season


def by_dates(db, first: _dt.date, last: _dt.date):
    """La misma base, vista como si [first, last] (semanas completas) fuera una sola temporada, la
    `first.year`: para informes «desde / hasta» que cruzan temporadas. Solo para leer; comparte la
    conexión y no afecta a quien siga usando `db`."""
    import copy
    view = copy.copy(db)
    view.date_range = (min(first, last), max(first, last))
    return view


def week_ref(db, season: int) -> _dt.date:
    """Día desde el que se cuentan los números de semana visibles de la temporada."""
    r = getattr(db, "date_range", None)
    return r[0] - _dt.timedelta(days=r[0].weekday()) if r else db.season_start(season)


def set_start(db, season: int, day: _dt.date | None) -> None:
    """Mueve el marcador de la temporada (None: vuelve al sugerido del cultivo)."""
    if day is None:
        # Nulo y no borrado: un ajuste borrado no viaja, y la fecha movida volvería de otro equipo.
        db.set_setting(f"{KEY}{season}", None)
    elif day.year != season:
        raise ValueError(f"El inicio de la {ph.season_title(season).lower()} debe ser un día de {season}.")
    else:
        db.set_setting(f"{KEY}{season}", day.isoformat())
    db.log("update", "season_mark", season, day.isoformat() if day else "sugerido")


def sql(db, season: int, alias: str = "w") -> tuple[str, tuple]:
    """(condición, parámetros) de las semanas de una temporada visible."""
    cal = Calendar(db)
    if not cal.free:
        return f"{alias}.season=?", (season,)
    return (f"(substr({alias}.start_date, 1, 10) >= ? AND substr({alias}.start_date, 1, 10) < ?)",
            (cal.monday(season).isoformat(), cal.monday(season + 1).isoformat()))


def rows(db, items: list[dict]) -> list[dict]:
    """Filas con «start_date» (semanas o registros con los datos de su semana): su «season» y su
    «week_number», si los traen, pasan a los visibles."""
    cal = Calendar(db)
    if not cal.free:
        return items
    refs: dict[int, _dt.date] = {}
    for r in items:
        day = _dt.date.fromisoformat(r["start_date"][:10])
        season = cal.season_for(day)
        if season not in refs:
            refs[season] = week_ref(db, season)
        if "season" in r:
            r["season"] = season
        if "week_number" in r:
            n = ph.week_number_for(day, refs[season])
            r["week_number"] = n + .5 if float(r["week_number"]) % 1 else n
    return items


# ------------------------------------------------------------------ datos anotados por año
# Parámetros de la ficha, campos propios y fotos adjuntas sin semana se guardan con el año de la
# temporada. Los escritos cuando la app cortaba en abril pueden estar en el año siguiente.
_ANNUAL = (("variety_metrics", "updated_at", ""), ("custom_fields", "updated_at", ""),
           ("variety_attachments", "captured_at", " AND week_id IS NULL"))


def annual_pending(db, season: int, variety_id: int | None = None) -> list[dict]:
    """[{table, id, variety_id}] guardados en la temporada siguiente pero escritos dentro de esta:
    para avisar; no se mueven solos (move_annual)."""
    cal = Calendar(db)
    if not cal.free:
        return []
    lo, hi = cal.monday(season).isoformat(), cal.monday(season + 1).isoformat()
    out = []
    for table, col, extra in _ANNUAL:
        q = (f"SELECT id, variety_id FROM {table} WHERE season=? AND substr({col}, 1, 10) >= ? "
             f"AND substr({col}, 1, 10) < ?{extra}")
        params = [season + 1, lo, hi]
        if variety_id is not None:
            q += " AND variety_id=?"
            params.append(variety_id)
        out += [{"table": table, **r} for r in db.query(q, tuple(params))]
    return out


def move_annual(db, season: int, variety_id: int | None = None, items: list | None = None) -> tuple[int, int]:
    """Pasa a esta temporada lo de annual_pending (lo pidió la persona). Lo que ya existe aquí no se
    pisa: queda donde estaba. items: solo esos de annual_pending (los demás se descartaron).
    Devuelve (movidos, no movidos)."""
    import sqlite3
    moved = kept = 0
    for r in annual_pending(db, season, variety_id) if items is None else items:
        try:
            db.execute(f"UPDATE {r['table']} SET season=? WHERE id=?", (season, r["id"]))
            moved += 1
        except sqlite3.IntegrityError:
            kept += 1
    if moved:
        db.log("move", "annual", season, f"{moved} dato(s) desde la temporada siguiente")
    return moved, kept
