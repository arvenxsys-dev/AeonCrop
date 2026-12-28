# Ficha: trigo (*Triticum aestivum* y *Triticum durum*)

- **Estado:** en curso. Escala BBCH, días grado, calendario, heladas, variedades, umbrales y sanidad se pueden
  programar. Faltan las malezas y datos medidos fuera de La Araucanía.
- **Última revisión:** 2026-12-28
- **Zona a la que aplica:** Chile centro-sur y sur; lo más medido es Vilcún, La Araucanía.
- **Resumen:** es el cultivo que **mejor calza con lo que la app ya tiene**: INIA validó en el sur la misma
  temperatura base de 5 °C, y la escala BBCH sigue un solo orden. Lo que cambia es que se cuenta **desde la
  siembra**, y que se mide en espigas por metro cuadrado y no por planta.

Los números F1, F2… remiten a la sección 11. Confianza: **Alta**, **Media** o **Baja** (reglas en
[`PLANTILLA.md`](PLANTILLA.md)). «Supuesto» marca lo deducido aquí.

**Palabras que se repiten:** la **macolla** es el brote lateral que puede dar otra espiga. La **hoja bandera** es la
última hoja, la que más alimenta el grano. **Espigadura** es cuando sale la espiga, y **antesis**, la floración.
**qqm/ha** son quintales métricos por hectárea: 10 qqm son 1 tonelada.

## 1. Identidad

| Campo | Valor | Fuente | Confianza |
|---|---|---|---|
| Clave | `trigo` | app | — |
| Nombre científico | *Triticum aestivum* (pan) y *Triticum durum* (candeal, para pastas) | F6 | Alta |
| Tipo | Cereal anual, sembrado en hileras o al voleo | F5 | Alta |
| Superficie en Chile | 210.042 ha de trigo blanco en 2025-26 | F4 | Alta |
| Dónde se siembra | La Araucanía, 46 % del total en 2024-25 | F8 | Alta |
| Rendimiento promedio | 66,3 qqm/ha en 2025-26 | F4 | Alta |
| Datos que la app debe pedir | **Fecha de siembra**, variedad, **hábito**, dosis de semilla, cultivo anterior y riego | F5, F6 | Supuesto |

El cultivo anterior importa: trigo sobre trigo aumenta el mal del pie y la septoriosis (F13).

### El hábito manda la fecha de siembra

| Hábito | Qué necesita | Siembra en el sur | Fuente |
|---|---|---|---|
| Invernal | Frío para sacar espiga | Fines de abril a fines de junio | F5, F6 |
| Alternativo | Muy poco frío | Fines de abril a mediados de agosto | F5 |
| Primaveral | Nada de frío | Agosto a mediados de septiembre | F5, F6 |

**Un trigo invernal sembrado tarde no da grano.** En Chillán, desde la segunda quincena de agosto espigó solo en
parte, y después del 15 de septiembre no produjo (F16). Es un aviso simple y con buen respaldo.

## 2. Escala BBCH

Escala con nombres propios y los hitos marcados: **[`trigo_bbch.csv`](trigo_bbch.csv)** (62 estados). Fuente:
Witzenberger et al. (1989) y Lancashire et al. (1991), en la monografía BBCH (F1). Confianza alta. Sirve también para
**cebada, avena y centeno**.

- INIA usa la escala de **Zadoks**, con el prefijo Z. Se corresponde con esta en los estados principales: Z21 es 21 y
  Z65 es 65.
- El 3 va de 30 a 39: el **39 es la hoja bandera completa**, el estado más importante para la sanidad.
- El 4 es la espiga dentro de la vaina («embuche») y el 5, la espiga saliendo.
- El grano se reconoce con la uña: en 85 la marca no queda, en 87 queda y en 89 ya no se puede partir.
- No tiene 891 a 899. Hay un 92 (sobremaduro), que la app no usa en otros cultivos.

**Hitos para informes:** 09 emergencia, 21 inicio de macolla, 31 primer nudo, 39 hoja bandera, 55 media espigadura,
65 plena flor, 75 grano lechoso, 89 madurez y 99 cosecha.

### Qué cambia en la app

- **Un solo estado por cuartel sí alcanza.** Es lo más simple desde frambuesa.
- El tallo puede empezar a alargarse antes de terminar la macolla: se pasa de 2 a 30 directamente (F1).
- No hay plantas individuales: el muestreo se hace **por metro cuadrado o por metro de hilera**.
- El inicio se cuenta desde la siembra, igual que en papa. Aquí la **temporada desde el 1 de abril sí sirve**: las
  siembras del sur parten a mediados de abril y la cosecha termina en febrero.

## 3. Calendario esperado

### Medido en Vilcún, La Araucanía, temporada 2012-13 (F3)

| Hábito | Siembra | Espigadura | Floración | Madurez de cosecha |
|---|---|---|---|---|
| Invernal, 4 variedades | 16 may | 12 a 29 nov | 20 nov a 7 dic | 10 a 26 ene |
| Invernal | 25 jun | 18 nov a 1 dic | 28 nov a 12 dic | 15 a 26 ene |
| Alternativo, 5 variedades | 16 may | 9 a 23 nov | 17 a 29 nov | 11 a 21 ene |
| Alternativo | 25 jun | 14 a 27 nov | 23 nov a 5 dic | 14 a 22 ene |
| Alternativo | 6 ago | 7 a 12 dic | 14 a 19 dic | 21 a 31 ene |

Confianza **Alta**, de una temporada. **Sembrar 40 días antes adelantó la espiga menos de dos semanas**: por eso conviene
estimar con días grado y no con días de calendario. La fuente tiene cruzados los totales de días de Kumpa-INIA; aquí
se usaron solo las fechas.

De espigadura a cosecha pasan unos 60 días en la zona centro-sur (F17): 30 hasta grano lechoso, 14 hasta pastoso, 8
hasta semiduro y 8 hasta seco.

En riego de Ñuble, un trigo primaveral sembrado en agosto espigó entre el 5 y el 15 de noviembre (F16).

## 4. Días grado y frío

**Base 5 °C, contados desde la siembra.** Validado por INIA Carillanca en ensayos del sur (F2).

| Etapa | Código | Días grado, promedio | Rango en campo |
|---|---|---|---|
| Germinación | 00 a 09 | 30 | — |
| Plántula | 10 a 19 | 80 | — |
| Macolla | 20 a 29 | 140 | 130 a 350 |
| Alargamiento del tallo | 30 a 39 | 300 | — |
| Espiga en la vaina | 40 a 49 | 520 | — |
| Espigadura | 50 a 59 | 600 | — |
| Floración | 60 a 69 | 680 | 650 a 800 |
| Llenado de grano | 70 a 79 | 800 | — |
| Madurez | 90 a 99 | 1.075 | 1.050 a 1.200 |

- Confianza **Alta** para La Araucanía. La fuente da un valor por etapa, sin decir si es el inicio o el centro: se
  propone usarlo como **inicio aproximado** (supuesto).
- En invernadero los valores suben: 850 a 1.100 a floración y 1.200 a 1.700 a madurez. **No mezclar las dos series.**
- **Contradicción:** en otro ensayo del mismo centro se cosecharon 1.270 y 1.643 días grado después de la siembra
  (F19). Es la fecha de cosecha, que puede ser bastante posterior a la madurez.
- **La app ya usa base 5 °C, pero suma desde el 1 de septiembre.** En trigo hay que sumar desde la siembra. Con ese
  cambio, su cálculo queda respaldado.

**Frío:** los invernales necesitan frío y los alternativos, muy poco (F5). No se encontró cuántas horas: **falta**.

## 5. Heladas, calor, agua y lluvia

### Helada: temperatura que daña, tras 2 horas (F3)

| Estado | Código | Temperatura | Efecto en el rendimiento |
|---|---|---|---|
| Macolla | 21 a 29 | −11 °C | Suave a moderado |
| Alargamiento del tallo | 31 a 39 | −4 °C | Moderado a severo |
| Espiga en la vaina | 41 a 49 | −2 °C | Moderado a severo |
| **Espigadura** | 51 a 59 | **−1 °C** | **Severo** |
| **Floración** | 61 a 69 | **−1 °C** | **Severo** |
| Grano lechoso | 71 a 77 | −2 °C | Moderado a severo |
| Grano pastoso | 83 a 87 | −2 °C | Suave a moderado |

Confianza **Alta**: tabla de Nebraska adaptada por INIA. En Vilcún hubo −2,6 °C el 22 de noviembre de 2012. Las
siembras que ya estaban en flor o recién pasadas rindieron menos que las más atrasadas: 11 a 20 % menos en tres
variedades invernales y 25 a 50 % en las alternativas. **El daño fue mayor justo después de la flor.**

**Propuesta:** avisar en 0 °C de `51` a `77`, en −3 °C de `31` a `39` y no avisar en macolla (supuesto, con 1 °C de
margen). Señal para la app: espigas blancas y granos chupados una a dos semanas después (supuesto).

### Otras condiciones

| Condición | Efecto | Fuente | Confianza |
|---|---|---|---|
| Más de 30 °C en llenado | Grano más liviano | F2 | Alta |
| Falta de agua de espigadura a fin de llenado | Menos granos y más livianos | F10 | Alta |
| Lluvia con el trigo maduro | El grano pierde peso y puede **brotar en la espiga** | F17, F18 | Alta |
| Viento y lluvia con plantas altas | Tendedura (el trigo se acuesta) | F5, F7 | Alta |

En el sur, la probabilidad de lluvia en febrero llega a 40 % (F18). Un aviso de lluvia desde `89` hasta la cosecha es de
los más útiles que la app puede dar.

## 6. Variedades

| Variedad | Código | Hábito | Altura (cm) | Peso de 1.000 granos (g) | Roya estriada | Roya de la hoja | Septoria |
|---|---|---|---|---|---|---|---|
| Chevignon | CHV | Invernal tardío | 105 a 110 | 45 a 52 | R | MS | MR |
| Monarka INIA | MON | Invernal | 105 a 110 | 41 a 48 | R | MS | MR |
| Karnaval INIA | KAR | Invernal | 100 a 110 | 42 a 46 | R | MS | MR |
| Maxwell | MAX | Invernal | 90 a 95 | 45 a 56 | R | S | MR |
| Rocky INIA | ROC | Invernal precoz | 85 a 100 | 40 a 48 | R | S | MS |
| Kirón INIA | KIR | Invernal | 95 a 105 | 45 a 48 | R | R | MS |
| Dollinco INIA | DOL | Alternativo | 100 a 115 | 35 a 43 | MS | MS-S | MR |
| Pantera INIA CL | PAN | Primaveral | 85 a 95 | 46 a 48 | MS | MS | Escapa |
| Suri INIA | SUR | Primaveral | 85 a 100 | 40 a 46 | MR | MR | Escapa |
| Pandora INIA | PND | Primaveral | 85 a 95 | 46 a 48 | MS | MS | Escapa |
| Millán INIA | MIL | Primaveral precoz | 75 a 90 | 50 a 59 | MS-S | MS | Escapa |
| Queule INIA | QUE | Candeal | 85 a 95 | 55 a 60 | S | MS | Escapa |
| Lleuque INIA | LLE | Candeal | 80 a 90 | 65 a 70 | MS-S | MS-S | Escapa |

R resistente, MR medianamente resistente, MS medianamente susceptible, S susceptible. «Escapa» vale en siembras desde
junio. Fuentes: F6 (temporada 2022-23), F7, F8 y F9. Confianza **Alta**. El código es una propuesta.

- **La resistencia a royas se pierde con los años**, porque el hongo cambia (F11, F13). Conviene guardar la reacción con
  su año y no como un dato fijo.
- **Contradicción:** F6 (2022) da a Queule y Lleuque como susceptibles a roya estriada; F11 (2020) dice que no
  perdieron rendimiento. Se usa F6, la más nueva.
- Chevignon, Kirón y Dollinco se pueden tender por su altura (F6).

**No hay polinizantes:** el trigo se fecunda solo.

## 7. Mediciones

| Medición | Unidad | Cómo se toma | Cuándo | Referencia | Fuente | Confianza |
|---|---|---|---|---|---|---|
| Plantas por m² | n.º | Contar en un marco o en metros de hilera | `11` a `13` | **300 o más** | F5 | Alta |
| Tallos o macollas por m² | n.º | Igual | `29` a `31` | falta | — | — |
| **Espigas por m²** | n.º | Contar en un marco | Desde `59` | Más de 610 en un ensayo de alto rendimiento | F9 | Media |
| Granos por espiga | n.º | Desgranar una muestra de espigas | `85` a `89` | 31 a 48 en Monarka | F9 | Media |
| Peso de 1.000 granos | g | Pesar una muestra seca | Cosecha | Sección 6 | F6 | Alta |
| Humedad del grano | % | Medidor | Desde `87` | **12 a 14 para cosechar** | F17 | Alta |
| Peso del hectolitro | kg/hl | Balanza de hectolitro | Cosecha | 76 a 86 según variedad | F6 | Alta |
| Altura y tendedura | cm y % | Regla y a ojo | Desde `69` | Sección 6 | F6 | Alta |

Sin medidor: el grano está listo cuando **no se raya con la uña** y se quiebra al morderlo (F17).

**La foto puede servir más aquí que en los frutales:** las espigas quedan a la vista por encima, y el NDVI de satélite
funciona mejor en un potrero parejo que en hileras (supuesto; falta probarlo).

## 8. Rendimiento

```text
qqm por hectárea = espigas por m² × granos por espiga × peso de 1.000 granos (g) ÷ 10.000
```

Ejemplo: 450 espigas × 35 granos × 45 g ÷ 10.000 = 70,9 qqm/ha.

La cuenta sale de la definición de los tres componentes (F9) y **tiende a dar de más**. En un ensayo con cerca de 610
espigas, 48 granos y 41 a 48 g daría 120 a 140 qqm/ha, y se cosecharon 103 (F9). Marcar como «estimación». La
cuaja de 80 % de la app **no se usa aquí**.

| Situación | qqm/ha | Fuente | Confianza |
|---|---|---|---|
| Promedio nacional, 2025-26 | 66,3 | F4 | Alta |
| Promedio de La Araucanía, cerca de 2021 | Casi 60 | F5 | Alta |
| Promedio nacional hace 30 años | 45 | F8 | Alta |
| Suri con riego | Más de 100 | F6 | Media |
| Suri en secano | 70 a 75 | F6 | Media |
| Ensayos de Monarka, sur | 153 | F7 | Media |
| Cuatro predios con Monarka, uno con riego | 137 a 163 | F7 | Media |
| Vilcún, sin y con nitrógeno | 38, y 88 a 103 | F9 | Alta |

Los ensayos rinden cerca del doble que el promedio: no usarlos como meta de un predio.

**Nitrógeno por estado:** INIA lo reparte en 15 % con dos hojas (`12`), 40 % al inicio de macolla (`21`) y 45 % al final
(`29`) (F2, F9). La app puede **recordar el momento**; la dosis depende del análisis de suelo.

## 9. Plagas y enfermedades

**Ya tienen ficha en la app; basta asociarlas a trigo:** pulgones, gusano blanco (*Hylamorpha elegans*) y pololo café
(*Phytoloema herrmanni*) (F14). Gusano alambre ya se pidió para papa.

El **oídio de la app es de otra especie** (*Podosphaera*); el del trigo necesita ficha propia.

**Faltan:**

| Nombre | Nombre científico | Tipo | Cómo se reconoce | Época | Fuente |
|---|---|---|---|---|---|
| **Roya estriada** o polvillo estriado | *Puccinia striiformis* | Enfermedad, la principal | Pústulas amarillo anaranjadas **en líneas** a lo largo de la hoja | Desde ago o sep; 11 °C es lo ideal | F11 |
| Roya de la hoja o polvillo colorado | *Puccinia triticina* | Enfermedad | Pústulas rojizas **desordenadas** | Desde fin de nov; días de 20 a 25 °C | F13 |
| Septoriosis de la hoja | *Zymoseptoria tritici* | Enfermedad | Manchas secas con **puntos negros**; sube desde las hojas de abajo | Desde macolla; siembras tempranas | F12, F13 |
| Oídio del trigo | *Blumeria graminis* | Enfermedad | Polvillo blanco grisáceo | Siembra densa y mucho nitrógeno | F13 |
| Mal del pie | *Gaeumannomyces graminis* | Enfermedad de raíz | Raíz y cuello **negros**; espigas blancas, en manchones | Trigo sobre trigo, mal drenaje | F6, F13 |
| Mancha ocular aguda | *Rhizoctonia cerealis* | Enfermedad de tallo | Mancha ovalada en la base, borde café y centro claro; el trigo se tiende | Clima frío y húmedo | F6 |
| Carbón volador | *Ustilago tritici* | Enfermedad | Espiga convertida en polvo negro | Espigadura; viene en la semilla | F13 |
| Carbón cubierto | *Tilletia* spp. | Enfermedad | Granos llenos de polvo negro, a veces con olor a pescado | Cosecha; viene en la semilla | F13 |
| Enanismo amarillo | Virus VEAC | Virus que llevan los pulgones | Descripción: falta | falta | F14 |
| Zancudo patón | *Tipula apterogyne* | Plaga | Larva plomiza sin patas en suelo mojado; corta plantas en el cuello | Invierno, suelo arcilloso | F14 |

**Diferencias útiles para la guía:** estriada en líneas, de la hoja en desorden. Y las **espigas blancas** tienen dos
causas que se confunden: helada (raíz sana) o mal del pie (raíz negra) (supuesto, al cruzar F3 y F13).

### Umbrales publicados en Chile

**Pulgones, por tallo** (F15). Revisar cada semana: cuatro líneas en el potrero, 10 tallos cada 30 pasos, y promediar.

| Estado | Pulgones por tallo | En la espiga |
|---|---|---|
| Macolla | Más de 2 | — |
| Encañado | Más de 10 | — |
| Hoja bandera a floración | Más de 20 a 25 en hojas | Más de 5 |
| Espigadura a grano lechoso | Más de 20 a 25 en hojas | Más de 10 |

Confianza **Media**: son de los años 70. Desde los 80 casi nunca se superan, gracias a avispas parasitoides y chinitas
(F14). La app debe **mostrar también los pulgones momificados**, porque son señal de que el control natural funciona.

| Enfermedad | Cuándo preocuparse | Fuente | Confianza |
|---|---|---|---|
| Roya estriada | 10 a 20 % de las hojas con pústulas, antes de `39` | F11 | Alta |
| Roya estriada, variedad susceptible | Desde las **primeras pústulas** | F13 | Media |
| Septoriosis | Más de 30 % de las plantas con puntos negros | F12 | Alta |

- **Proteger la hoja bandera es la clave**: revisar cada semana entre `31` y `39` (supuesto para la frecuencia).
- Gusanos blancos: sin umbral en Chile. En otros países se usan 200 larvas por m² (F14).
- La app debe decir «conviene revisar», sin recomendar productos.

**Alertas por clima:** roya estriada necesita 3 horas de hoja mojada y menos de 23 °C (F11). Septoriosis, humedad sobre
90 % y hoja mojada, mejor entre 18 y 22 °C (F12). No se encontró una regla validada en Chile: **no programar** aún.

## 10. Contradicciones, lo que falta y qué programar

**Contradicciones:** días grado a cosecha (sección 4), roya en candeales (6), rendimiento calculado y medido (8) y cuándo
actuar con roya (9).

**Falta:** malezas del trigo, horas de frío, macollas por m² de referencia, síntomas del enanismo amarillo, y fechas y
días grado de otras regiones.

**Para revisar en terreno:** anotar siembra, espigadura y madurez en dos temporadas ajusta los días grado. Y contar
espigas en 5 marcos por potrero, con la cosecha real al lado, dirá cuánto exagera la fórmula.

**Para programar, por orden de respaldo**

1. Fecha de siembra, hábito y `trigo_bbch.csv`.
2. Días grado base 5 °C **desde la siembra**, con aviso de hoja bandera, espigadura y madurez.
3. Aviso de helada por estado, con la tabla de la sección 5.
4. Aviso de siembra tardía en trigos invernales.
5. Umbral de pulgones y fichas de sanidad; primero roya estriada.
6. Rendimiento por espigas, marcado como «estimación», y aviso de lluvia con el trigo maduro.

No programar todavía: alertas de enfermedades por clima ni conteo de espigas por foto.

## 11. Fuentes

Consultadas el 2026-12-28.

| N.º | Autor, año y título | Enlace | ¿Se abrió? | Zona |
|---|---|---|---|---|
| F1 | Meier (editor), 2001. Monografía BBCH; cereales de Witzenberger 1989 y Lancashire 1991 | [PDF](https://www.masaf.gov.it/flex/AppData/WebLive/Agrometeo/MIEPFY800/BBCHengl2001.pdf) | Sí | General |
| F2 | Meier y otros, 2025. Grados día para el manejo fenológico del trigo (Informativo 233) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/4b6b8836-5108-432f-9087-5c6630b7cd6d/content) | Sí | La Araucanía |
| F3 | Jorquera, Zúñiga y Jobet, 2013. Heladas tardías de 2012-13 y rendimiento de trigo | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/f76d37cd-1e27-4452-af04-729909ae7d45/content) | Sí | La Araucanía |
| F4 | Odepa e INE, 2026. Encuesta Nacional Agropecuaria 2025-26, cosecha | [Odepa](https://www.odepa.gob.cl/publicaciones/noticias/agro-en-la-prensa/ena-cosecha-cultivo-de-trigo-blanco-alcanzo-una-produccion-de-138-millones-de-quintales-metricos-en-el-periodo-2025-2026) | Sí | Chile |
| F5 | Jobet y otros, 2022. Recomendaciones técnicas para trigo en La Araucanía (Informativo 161) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/5e507add-e8ba-4c5a-ae3c-55c83c96eadc/content) | Sí | La Araucanía |
| F6 | INIA, 2022. Recomendación nacional de variedades, temporada 2022-23 | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/40e882c8-1c0c-491a-8f53-20a8b8dc806e/content) | Sí | Metropolitana a Los Lagos |
| F7 | Jobet, 2024. Karnaval INIA y Monarka INIA (Informativo 212) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/063ca5a7-a516-47a4-977d-40a54ccdd607/content) | Sí, en parte | Sur |
| F8 | Jobet, 2025. Rocky INIA y Chevignon (Informativo 240) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/87ab480b-7402-47b8-bc60-d8c2764d6ee7/content) | Sí, en parte | Centro-sur y sur |
| F9 | Meier y otros, 2026. Respuesta de Monarka al nitrógeno (Informativo 256) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/2551a0c5-9ccc-4a32-a196-8f7a63833d28/content) | Sí, en parte | La Araucanía |
| F10 | López-Olivari y otros, 2026. Trigo invernal: eficiencia hídrica y riego (Informativo 259) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/c66288a6-e2a6-42ce-8d2f-aa3ceb277014/content) | Sí, en parte | La Araucanía |
| F11 | Vera, 2020. Roya estriada, la principal patología foliar del trigo | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/23e616e3-591d-4a6f-93c5-421432a35370/content) | Sí, en parte | Ñuble |
| F12 | Madariaga y Vera, 2017. Septoriosis de la hoja del trigo (Ficha 75) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/823c6098-bf0c-44bb-b04d-e44ec459477d/content) | Sí | Ñuble al sur |
| F13 | Galdames, 2013. Principales enfermedades del trigo en el borde costero (Boletín 281) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/3044c897-b2a8-47b5-a112-17a30510a3ca/content) | Sí | La Araucanía, costa |
| F14 | Gerding y Devotto, 2004. Principales insectos perjudiciales en trigo (Boletín 114) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/4b93a2cb-d4e1-4dc8-849c-eebb63850f05/content) | Sí | Chile |
| F15 | Gerding y Devotto, 2001. Guía de campo de los pulgones del trigo | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/bd94dd01-fa88-4a4e-bc06-9a339126e116/content) | Sí | Chile |
| F16 | Mellado, 1989. Fecha de siembra óptima para trigos (IPA Quilamapu 39) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/fd703c1a-7d14-4403-ac3b-b6b131012b54/content) | Sí, en parte | Ñuble, riego |
| F17 | Mellado y Matus, 1991. Cuándo cosechar el trigo (IPA Quilamapu 50) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/1f39d6cf-c8a2-4387-b890-346805bca220/content) | Sí | Centro-sur |
| F18 | Jobet y otros, 2009. Trigo en el sur: brotación en la espiga (Tierra Adentro 83) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/8d92ea4a-6dd1-4865-ae27-c29461a4ade5/content) | Sí | La Araucanía |
| F19 | Meier y otros, 2026. Fertilización nitrogenada en Chevignon (Informativo 255) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/38911402-e646-400d-9a2a-e2e35dbf03a9/content) | Sí, en parte | La Araucanía |
