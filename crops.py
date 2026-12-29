"""
crops.py
========
Cultivos de la app (un «módulo» por cultivo, todos con el mismo entorno):

AeonCrop (app Lab) reúne los módulos:

* Frambuesa  (el de siempre: sus datos siguen en la carpeta de datos raíz).
* Arándano   (datos en «cultivos/arandano»).
* Cranberry  (datos en «cultivos/cranberry»).

Cada cultivo tiene su escala fenológica (phenology.py), sus variedades iniciales, su
carpeta en Google Drive («AeonCrop/<módulo>») y su color de fruta (ui/theme.py).
Elegir un cultivo (`activate`) deja todo listo para abrir su entorno.

Puro Python (sin Kivy): lo usa también el servicio de recordatorios.
"""
from __future__ import annotations

from dataclasses import dataclass

DRIVE_TOP = "AeonCrop"           # carpeta grande en «Mi unidad» con un módulo por cultivo
DRIVE_TOP_OLD = "App Fenología"  # nombre anterior (se renombra la primera vez)


@dataclass(frozen=True)
class Growth:
    """Variables propias de cada cultivo (fuentes en investigacion/<cultivo>.md). Sin valores por
    defecto a propósito: un cultivo nuevo trae las suyas, no hereda las de frambuesa."""
    tbase: float             # °C: bajo esta temperatura no suma días grado
    gdd_start: tuple         # (mes, día) desde el que se suman los días grado
    season_start: tuple      # (mes, día) sugerido de inicio: después de la última cosecha. Es una
    #                          guía para agrupar por fecha (temporada.py); no limita lo que se anota
    tbase_provisional: bool = False      # base sin respaldo firme: se avisa donde se muestra
    ttop: float | None = None            # °C: la máxima del día se corta aquí y la mínima sube a la
    #                                      base antes de promediar (sin tope: media − base)


@dataclass(frozen=True)
class Crop:
    id: str                  # clave interna (carpeta de datos, ajustes)
    name: str                # «Arándano»
    app: str                 # carpeta en Drive y clave en la web: «Arándano»
    species: str             # nombre científico
    fruit: str               # «arándano» (en textos)
    subdir: str | None       # carpeta de datos dentro de la raíz (None = la raíz misma)
    varieties: tuple         # variedades iniciales (nombre, código)
    growth: Growth           # temperatura base, inicio de los días grado y de la temporada
    old_app: str = ""        # nombre anterior (su carpeta de Drive se renombra la primera vez)

    @property
    def drive_folder(self) -> str:
        return self.app


CROPS: dict[str, Crop] = {
    "arandano": Crop(
        "arandano", "Arándano", "Arándano", "Vaccinium corymbosum", "arándano",
        "cultivos/arandano",
        (("Duke", "DUK"), ("Legacy", "LEG"), ("Brigitta", "BRI"), ("Emerald", "EME"),
         ("Ventura", "VEN")),
        Growth(7.0, (9, 1), (6, 1), tbase_provisional=True),
        "PhenoBlue"),
    "cranberry": Crop(
        "cranberry", "Cranberry", "Cranberry", "Vaccinium macrocarpon", "cranberry",
        "cultivos/cranberry",
        (("Stevens", "STE"), ("Ben Lear", "BL"), ("Pilgrim", "PIL"), ("HyRed", "HYR"),
         ("Mullica Queen", "MQ")),
        Growth(5.0, (9, 1), (7, 1), ttop=29.4),   # cosecha de marzo a fines de junio
        "PhenoCran"),
    "frambuesa": Crop(
        "frambuesa", "Frambuesa", "Frambuesa", "Rubus idaeus", "frambuesa", None,
        (("Código 11", "C11"), ("Código 31", "C31"), ("Código 24", "C24"),
         ("Código 55", "C55"), ("Código 81", "C81"), ("Cascade Harvest", "CH"),
         ("Lagorai", "LAG"), ("Meeker", "MEE"), ("Regina", "REG"), ("Wakefield", "WAK")),
        Growth(5.0, (9, 1), (6, 1)),          # la segunda cosecha llega a abril o mayo
        "PhenoRubus"),
}
DEFAULT = "frambuesa"

# El módulo se llama igual para todos los cultivos (sus nombres anteriores
# solo se reconocen para renombrar carpetas de Drive: Crop.old_app).
MODULE = "Fenología y mediciones"

# Cultivos del selector del inicio (fruto dibujado en assets/crops_fruit/<id>.png) y su
# mascota (del nombre científico o en inglés: Rubus, Fragaria, Corylus…). Los que no están en CROPS aún no tienen escala ni datos: se ven «Próximamente».
CATALOG = (
    ("frambuesa", "Frambuesa", "Frutal", "Rubi"),
    ("arandano", "Arándano", "Frutal", "Blu"),
    ("cerezo", "Cerezo", "Frutal", "Cherr"),
    ("manzano", "Manzano", "Frutal", "Malú"),
    ("vid", "Vid", "Frutal", "Grapi"),
    ("nogal", "Nogal", "Frutal", "Jugla"),
    ("avellano", "Avellano europeo", "Frutal", "Cory"),
    ("frutilla", "Frutilla", "Frutal menor", "Fragi"),
    ("trigo", "Trigo", "Cultivo", "Triti"),
    ("maiz", "Maíz", "Cultivo", "Zea"),
    ("tomate", "Tomate", "Hortaliza", "Lyco"),
    ("papa", "Papa", "Hortaliza", "Tuber"),
)

MASCOTS = {cid: mascot for cid, _name, _kind, mascot in CATALOG} | {"cranberry": "Bacsi"}


def mascot(crop_id: str | None = None) -> str:
    """Nombre de la mascota del cultivo: «Rubi»."""
    return MASCOTS.get(crop_id or _current) or MASCOTS[DEFAULT]


def title(crop_id: str | None = None) -> str:
    """«Fenología y mediciones · Frambuesa»."""
    return f"{MODULE} · {get(crop_id).name}"


def by_app(app: str) -> Crop | None:
    """Cultivo por el nombre de su módulo, el de ahora o el anterior."""
    return next((c for c in CROPS.values() if app and app in (c.app, c.old_app)), None)


_current = DEFAULT


def get(crop_id: str | None = None) -> Crop:
    return CROPS.get(crop_id or _current) or CROPS[DEFAULT]


def current() -> Crop:
    return CROPS[_current]


def activate(crop_id: str) -> Crop:
    """Deja el cultivo listo: carpeta de datos, escala BBCH y calendario esperado. La
    interfaz (colores, logos) la cambia ui/theme.configure."""
    global _current
    if crop_id not in CROPS:
        crop_id = DEFAULT
    _current = crop_id
    import platform_utils
    platform_utils.set_crop_dir(CROPS[crop_id].subdir)
    import phenology
    phenology.set_crop(crop_id)
    try:
        import training_labels          # IA+ (solo en la app Lab): clases de las cajas
        training_labels.set_crop(crop_id)
    except ImportError:
        pass
    return CROPS[crop_id]
