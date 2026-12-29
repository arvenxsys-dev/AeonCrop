# Base de conocimiento de cultivos

Investigación agronómica para AeonCrop, con prioridad en Chile centro-sur (hemisferio sur).
Aquí solo hay información técnica general, con sus fuentes. No va código, ni planes, ni datos de
empresas, predios o personas.

- [`PLANTILLA.md`](PLANTILLA.md): qué debe traer la ficha de cada cultivo, con frambuesa de ejemplo.
- [`avance.csv`](avance.csv): la tabla de abajo, para abrir en una planilla.
- [`variables_cultivos.csv`](variables_cultivos.csv): los valores de los trece cultivos en una sola tabla, para programar.
  [`variables_cultivos.md`](variables_cultivos.md) explica cómo leerla.
- `<cultivo>.md`: una ficha por cultivo, con el nombre de su clave en `crops.py` (`arandano.md`).
  Hay trece, una para cada cultivo: [`arandano.md`](arandano.md), [`cerezo.md`](cerezo.md), [`avellano.md`](avellano.md),
  [`manzano.md`](manzano.md), [`vid.md`](vid.md), [`frutilla.md`](frutilla.md), [`nogal.md`](nogal.md),
  [`papa.md`](papa.md), [`trigo.md`](trigo.md), [`maiz.md`](maiz.md),
  [`tomate.md`](tomate.md), [`cranberry.md`](cranberry.md) y [`frambuesa.md`](frambuesa.md), con sus escalas en
  [`arandano_bbch.csv`](arandano_bbch.csv),
  [`cerezo_bbch.csv`](cerezo_bbch.csv), [`avellano_estados.csv`](avellano_estados.csv),
  [`manzano_bbch.csv`](manzano_bbch.csv), [`vid_bbch.csv`](vid_bbch.csv),
  [`frutilla_bbch.csv`](frutilla_bbch.csv), [`nogal_estados.csv`](nogal_estados.csv),
  [`papa_bbch.csv`](papa_bbch.csv), [`trigo_bbch.csv`](trigo_bbch.csv),
  [`maiz_bbch.csv`](maiz_bbch.csv), [`tomate_bbch.csv`](tomate_bbch.csv),
  [`cranberry_bbch.csv`](cranberry_bbch.csv) y [`frambuesa_bbch.csv`](frambuesa_bbch.csv).

## Qué tiene hoy cada cultivo en la app

Revisado en el código de `claude/lab-1.2` el 2026-12-27.

**Tiene**: está en la app. **Parcial**: está, pero incompleto. **Prestado**: usa el valor de
frambuesa o uno igual para todos. **Falta**: no hay nada.
Que un dato esté en la app no significa que esté respaldado: ver «Datos sin fuente».

| Cultivo | Escala BBCH | Calendario esperado | Días grado | Variedades | Mediciones propias | Rendimiento | Sanidad (fichas) | Ficha |
|---|---|---|---|---|---|---|---|---|
| Frambuesa | Tiene (64 estados); por corregir | Tiene; maduración atrasada | Tiene | Tiene (10) | Tiene | Tiene | Tiene (90) | [En curso](frambuesa.md) |
| Arándano | Tiene (27); por corregir | Tiene | Prestado | Parcial (5) | Prestado | Parcial | Tiene (89) | [En curso](arandano.md) |
| Cranberry | Tiene (24); por corregir | Tiene | Prestado, pero sirve | Parcial (5) | Prestado | Parcial | Tiene (54) | [En curso](cranberry.md) |
| Cerezo | Falta | Falta | Falta | Falta | Falta | Falta | Falta | [En curso](cerezo.md) |
| Manzano | Falta | Falta | Falta | Falta | Falta | Falta | Falta | [En curso](manzano.md) |
| Vid | Falta | Falta | Falta | Falta | Falta | Falta | Falta | [En curso](vid.md) |
| Nogal | Falta | Falta | Falta | Falta | Falta | Falta | Falta | [En curso](nogal.md) |
| Avellano europeo | Falta | Falta | Falta | Falta | Falta | Falta | Falta | [En curso](avellano.md) |
| Frutilla | Falta | Falta | Falta | Falta | Falta | Falta | Falta | [En curso](frutilla.md) |
| Trigo | Falta | Falta | Falta | Falta | Falta | Falta | Falta | [En curso](trigo.md) |
| Maíz | Falta | Falta | Falta | Falta | Falta | Falta | Falta | [En curso](maiz.md) |
| Tomate | Falta | Falta | Falta | Falta | Falta | Falta | Falta | [En curso](tomate.md) |
| Papa | Falta | Falta | Falta | Falta | Falta | Falta | Falta | [En curso](papa.md) |

Los diez últimos figuran «Próximamente»: solo tienen nombre, dibujo del fruto y mascota.
Cranberry funciona en la app, pero no está en la lista `CATALOG` de `crops.py`.

Sanidad cuenta las fichas de plagas, malezas y enfermedades de `scout_guide.py` que se aplican a
cada cultivo; muchas se comparten entre los tres.

## Datos sin fuente

Estos valores están en el código sin una fuente anotada. No se sabe si son correctos: hay que
buscarles respaldo al hacer cada ficha.

| Dato | Valor en la app | Cultivos | Dónde |
|---|---|---|---|
| Temperatura base | 5 °C | los tres | `degree_days.py`, `TBASE` |
| Inicio del conteo de días grado | 1 de septiembre | los tres | `degree_days.py`, `BIOFIX` |
| Peso medio del fruto | 4,0 g · 1,8 g · 1,2 g | frambuesa · arándano · cranberry | `rendimiento.py`, `FRUIT_WEIGHT` |
| Botones y flores que llegan a fruto | 80 % | los tres | `rendimiento.py`, `FRUIT_SET` |
| Calendario esperado por semana | tablas | los tres | `phenology.py`, `EXPECTED_*` |

Avance: la ficha de [arándano](arandano.md) respalda su peso de fruto (1,8 g, el de Brigitta) y pone en
duda la cuaja del 80 %. En [cranberry](cranberry.md) la base de 5 °C
y el 1 de septiembre sí tienen respaldo, pero la cuaja es de 30 a 50 % y el fruto pesa más de 1,2 g en casi todas
las variedades. En [frambuesa](frambuesa.md) la base, el
1 de septiembre y el calendario hasta la floración tienen respaldo; la maduración está atrasada y los 4 g no sirven
para todas las variedades. En arándano la base y el calendario siguen sin respaldo suficiente.
En [trigo](trigo.md), INIA sí validó la base de 5 °C, pero contada desde la siembra.
En [maíz](maiz.md) la base es 10 °C.

Las escalas citan sus fuentes (Meier 2001, que no incluye frambuesa: la original es Schmid
et al. 2001; Wichura et al. 2024; Villata y Ribera 2019). Se leyeron las de arándano y frambuesa para comprobar la app.
En arándano no coinciden 55, 59, 85 y 89; en frambuesa, 08, 09, 65, 82, 83 y 87. La de cranberry no se encontró.

## Diferencias que verá quien programe

1. **El hito «fruta madura (10 %)» usa el código 89-1, que en la app solo existe en frambuesa.** En
   arándano, cuya escala termina en 89, nunca se marca. En cranberry solo se alcanza con los códigos 93 o
   99, que significan aborto y pedúnculo vacío. La escala original de arándano **sí** tiene 891 a 899: hay
   que agregarlos (ver [arándano](arandano.md)). En cranberry no existen:
   conviene usar 81, 85 y 89 (ver [cranberry](cranberry.md)).
2. **El calendario esperado cuenta desde el 7 de septiembre, pero la semana 1 por defecto es ahora
   la del 1 de abril.** En una temporada sin fecha de inicio propia, el 9 de noviembre de 2026 da
   BBCH 95,5 en vez de 65. Afecta a la sugerencia automática del estado. Por eso las fichas nuevas
   dan el calendario **por fecha**, no por número de semana.
3. **Un solo estado por cuartel no alcanza en todos los cultivos.** En cerezo la flor va antes que la hoja, y en
   avellano y nogal hay que seguir por separado la flor femenina y la masculina (ver [avellano](avellano.md) y
   [nogal](nogal.md)). En
   frutilla hay flores y frutos maduros a la vez durante meses (ver [frutilla](frutilla.md)), y en
   tomate además se cuenta por racimo (ver [tomate](tomate.md)).
4. **El código de cosecha cambia según el cultivo:** 87 en cerezo y manzano, 89 en vid, y en maíz depende del destino. Conviene definirlo por
   cultivo, junto con la temperatura base y el inicio de temporada.
5. **Los cultivos anuales parten el día de plantación, no en una fecha fija.** En papa hay cuarteles plantados en
   junio y otros en enero, y después puede venir otro cultivo (ver [papa](papa.md)). En trigo se cuenta desde la
   siembra (ver [trigo](trigo.md)), y en maíz además hay que pedir el destino: choclo, ensilaje o grano se
   cosechan en estados distintos (ver [maíz](maiz.md)). En tomate se cuenta desde el trasplante.

## De dónde salen las escalas

La [monografía BBCH en inglés](https://www.masaf.gov.it/flex/AppData/WebLive/Agrometeo/MIEPFY800/BBCHengl2001.pdf)
(Meier, 2001; consultada el 2026-12-27) trae las escalas de cerezo, manzano, vid, frutilla, papa, trigo,
maíz y tomate, todas ya usadas. No se encontró en ella la de nogal ni la de avellano europeo.
Para avellano hay una de Paradinas et al. (2022) y para nogal una de Robin et al. (2024), de acceso abierto; ambas
siguen sin leer y, mientras tanto, esas fichas usan los estados de INIA.

## Cómo se trabaja

1. Se copia la plantilla a `<cultivo>.md` y se llena. Lo que no se encuentra queda como «falta».
2. Al terminar se actualizan esta tabla y `avance.csv`.
3. La coordinación une la rama y otro chat la programa.
