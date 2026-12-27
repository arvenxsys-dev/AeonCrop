# Ficha: <cultivo> (<nombre científico>)

> Copiar como `<clave>.md` y borrar las líneas que empiezan con «Guía» y los ejemplos.
> Los ejemplos son los valores que la app usa hoy en frambuesa: muestran el formato, **no son datos
> comprobados**.

- **Estado:** por hacer / en curso / lista para programar
- **Última revisión:** aaaa-mm-dd
- **Zona a la que aplica:** p. ej. Chile centro-sur, regiones de …
- **Resumen:** tres líneas con lo confirmado y lo que falta.

## Reglas para los datos

- Cada dato lleva el número de su fuente (F1, F2…) y su confianza:
  - **Alta:** publicación revisada, organismo oficial o centro de investigación, abierta y leída, de
    la misma zona o que no depende de ella.
  - **Media:** fuente seria de otra zona, o una sola fuente técnica o comercial.
  - **Baja:** deducido, sin leer el original, o fuentes que no coinciden.
- **Supuesto** se escribe junto al dato si es una deducción y no algo que diga la fuente.
- Si dos fuentes se contradicen, van las dos.
- Si no se encuentra, se escribe **falta**. No se rellena con un valor parecido.
- Un dato del hemisferio norte conserva su fecha original. Pasarlo al sur sumando seis meses es un
  supuesto de confianza baja.

## 1. Identidad

Guía: alimenta `crops.py`.

| Campo | Ejemplo (frambuesa) | Valor | Fuente | Confianza |
|---|---|---|---|---|
| Clave | `frambuesa` | | | |
| Nombre | Frambuesa | | | |
| Nombre científico | *Rubus idaeus* | | | |
| Tipo | Frutal | | | |
| Ciclo | Perenne, con cañas de dos años | | | |
| Tipos que cambian el calendario | Una cosecha (floricaña) / remontante (primocaña) | | | |
| Importancia en la zona (ha, año) | falta | | | |

## 2. Escala BBCH

Guía: alimenta `phenology.py` (escala y estadios principales). Citar la publicación de la escala.
Los nombres se escriben con palabras propias. Si dos partes de la planta van a ritmo distinto, como
la caña anual y el brote lateral en frambuesa, una columna para cada una. Indicar los estadios
principales que no se usan y si el cultivo tiene estados de otoño y receso.

| Código | Nombre corto | Cómo se reconoce en el campo | Se ve en la foto | Fuente | Confianza |
|---|---|---|---|---|---|
| 51 | Botones visibles | Se hacen visibles los primeros capullos | sí | | |
| 65 | Plena flor | 50 % de las flores abiertas o sin pétalos | sí | | |

**Subestadios propios.** Ejemplo: 89-1 = 10 % de los frutos cosechados.

**Hitos para informes y pronóstico.** Guía: de 5 a 7 códigos que **existan en la escala de este
cultivo**. En frambuesa: 51 botón visible, 61 inicio de flor, 65 plena flor, 71 cuaja, 81 inicio de
color, 89-1 fruta madura (10 %).

## 3. Calendario esperado

Guía: por fecha y zona, no por número de semana. Con rango, porque cambia entre años y variedades.

| Código | Fecha temprana | Fecha habitual | Fecha tardía | Zona y variedad | Fuente | Confianza |
|---|---|---|---|---|---|---|
| 65 | falta | semana del 9 de noviembre | falta | centro-sur, una cosecha | app, sin fuente | Baja |

## 4. Días grado y frío

Guía: alimenta `degree_days.py`. Anotar el método de cálculo: un total de días grado no sirve sin su
temperatura base, su método y su fecha de inicio.

| Dato | Ejemplo (frambuesa) | Valor | Fuente | Confianza |
|---|---|---|---|---|
| Temperatura base | 5 °C (app, sin fuente) | | | |
| Temperatura máxima útil | la app no la usa | | | |
| Método | media diaria menos base | | | |
| Inicio del conteo | 1 de septiembre (app, sin fuente) | | | |
| Requerimiento de frío | la app no lo usa | | | |
| Modelo del frío (horas, unidades, porciones) | la app no lo usa | | | |
| Temperaturas de daño por helada, por estado | falta | | | |

| Desde | Hasta | Días grado | Variedad y lugar | Fuente | Confianza |
|---|---|---|---|---|---|
| inicio | 65 | falta | | | |

## 5. Variedades

Guía: las presentes en Chile centro-sur primero. El código corto (2 a 4 letras) lo usa la app en los
nombres de las fotos y no puede repetirse.

| Variedad | Código | Época | Requerimiento de frío | Destino | Peso de fruto (g) | Fuente | Confianza |
|---|---|---|---|---|---|---|---|
| Meeker | MEE | falta | falta | falta | falta | | |

## 6. Mediciones

Guía: qué se mide en terreno y cómo. La app ya ofrece para todo cultivo peso de cosecha, Brix,
altura, número de cañas y de frutos, peso, calibre y firmeza de fruto, y vigor (`quick.py`); y por
planta cañas, primocañas, laterales y su largo (`plantas.py`), que son propias de frambuesa.

| Medición | Unidad | Cómo se toma | En qué estado | Rango normal | Fuente | Confianza |
|---|---|---|---|---|---|---|
| Largo de laterales | cm | falta | falta | falta | | |

## 7. Rendimiento

Guía: alimenta `rendimiento.py`. La cuenta actual es: frutos cuajados + % de cuaja × (botones +
flores), dividido por la parte de la planta fotografiada, por el peso del fruto y por las plantas por
hectárea. Decir si sirve para este cultivo o si necesita otra, como espigas × granos en trigo.

| Dato | Ejemplo (frambuesa) | Valor | Fuente | Confianza |
|---|---|---|---|---|
| Fórmula adecuada | frutos por planta | | | |
| Peso medio del fruto | 4,0 g (app, sin fuente) | | | |
| Cuaja | 80 % (app, sin fuente) | | | |
| Plantas por hectárea y marco | falta | | | |
| Rendimiento habitual y bueno (t/ha) | falta | | | |
| Días entre cosechas | 2 a 3, a máquina (app) | | | |

**Estructuras que se cuentan en la foto.** En frambuesa: yema, brote, botón, botón blanco, flor, flor
pasada, fruto verde, pintón y maduro. Conservar los nombres comunes entre cultivos.

## 8. Plagas, enfermedades y malezas

Guía: las principales de la zona. Solo reconocimiento y momento; sin recetas ni dosis de productos.
Revisar antes `scout_guide.py`: puede que la especie ya tenga ficha y baste con agregar el cultivo.

| Nombre | Nombre científico | Tipo | Cómo se reconoce | Estados de riesgo | ¿Ya está en la app? | Fuente | Confianza |
|---|---|---|---|---|---|---|---|

## 9. Contradicciones y lo que falta

- **Contradicciones:** qué dice cada fuente y cuál conviene usar mientras tanto.
- **Falta:** lo que se buscó y no se encontró.
- **Supuestos:** todo lo deducido.
- **Para revisar en terreno:** lo que solo se confirma con datos propios.

## 10. Fuentes

Guía: si no se pudo abrir, se dice; un dato visto solo en el resumen de un buscador es de confianza
baja.

| N.º | Autor, año y título | Enlace | Consultada | ¿Se abrió? | Zona |
|---|---|---|---|---|---|
| F1 | | | aaaa-mm-dd | sí / no | |
