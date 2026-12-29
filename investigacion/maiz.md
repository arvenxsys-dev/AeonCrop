# Ficha: maíz (*Zea mays*)

- **Estado:** en curso. Escala BBCH, días grado, calendario, momento de cosecha, rendimiento y sanidad se pueden
  programar. Faltan híbridos actuales, malezas y fechas medidas al sur de La Araucanía.
- **Última revisión:** 2026-12-28
- **Zona a la que aplica:** Chile central y centro-sur; en La Araucanía, sobre todo ensilaje y maíz dulce.
- **Resumen:** un solo estado por cuartel alcanza, porque la escala junta la flor masculina y la femenina. Lo que
  cambia es el **destino**: el mismo maíz se cosecha en tres momentos distintos si es para choclo, ensilaje o grano.
  Necesita calor: su temperatura base es **10 °C**, el doble de la que usa hoy la app.

Los números F1, F2… remiten a la sección 11. Confianza: **Alta**, **Media** o **Baja** (reglas en
[`PLANTILLA.md`](PLANTILLA.md)). «Supuesto» marca lo deducido aquí.

**Palabras que se repiten:** la **panoja** es la flor masculina, arriba de la planta. El **pelo** (estigmas) es la
flor femenina, que sale de la mazorca. **Chala** son las hojas que envuelven la mazorca. **Materia seca (MS)** es lo
que queda al quitar toda el agua. **qqm/ha** son quintales métricos por hectárea: 10 qqm son 1 tonelada.

## 1. Identidad

| Campo | Valor | Fuente | Confianza |
|---|---|---|---|
| Clave | `maiz` | app | — |
| Nombre científico | *Zea mays*; el maíz dulce es de la misma especie | F2 | Alta |
| Tipo | Cereal anual de primavera y verano, sembrado en hileras | F3 | Alta |
| Superficie en Chile | 120.725 ha en 2025-26 | F20 | Alta |
| Rendimiento promedio | 133,9 qqm/ha en 2025-26 | F20 | Alta |
| En Ñuble | Cerca de 7.000 ha al año de maíz para grano, hacia 2018 | F9 | Media |
| Datos que la app debe pedir | **Destino**, **fecha de siembra**, híbrido, precocidad, distancia entre hileras y riego | F3, F9 | Supuesto |

### El destino manda la cosecha

| Destino | Se cosecha en | Señal | Fuente |
|---|---|---|---|
| Choclo (choclero o dulce) | 75 (lechoso) | Pelo seco, chala verde y apretada, grano con leche | F7, F8 |
| Ensilaje | 83 a 87 | Planta entera con 30 a 35 % de materia seca | F11, F12 |
| Grano | Después de 87 | Grano con menos de 27 % de humedad | F13, F15 |

El vínculo entre cada destino y su código es supuesto: las fuentes describen el grano, no el código.

## 2. Escala BBCH

Escala con nombres propios y los hitos marcados: **[`maiz_bbch.csv`](maiz_bbch.csv)** (46 estados). Fuente: Weber y
Bleiholder (1990) y Lancashire et al. (1991), en la monografía BBCH (F1). Confianza alta.

- **No usa el 2 ni el 4.** Del 1 (hojas) pasa al 3 (tallo) y de ahí al 5 (panoja).
- El 19 es nueve hojas **o más**, y el 39, nueve nudos o más. Las hojas y el tallo avanzan a la vez: se anota el
  código mayor.
- El 6 describe panoja y pelo en el mismo código. Si no calzan, conviene anotar el que dice el pelo (supuesto):
  de él depende el grano.
- El **87 es la madurez fisiológica**: aparece un punto negro en la base del grano. Desde ahí ya no gana peso.
- INIA usa además otra escala: VE es la emergencia; V1, V2… las hojas; VT la panoja; R1 el pelo; R3 lechoso;
  R4 pastoso, y R6 madurez fisiológica (F2). R1 se parece a 63-65, R3 a 75, R4 a 85 y R6 a 87 (supuesto).

**Hitos para informes:** 09 emergencia, 16 seis hojas, 31 primer nudo, 59 panoja afuera, 65 plena flor, 75 grano
lechoso, 85 pastoso, 87 madurez fisiológica y 99 cosecha.

### Qué cambia en la app

| Qué | Por qué |
|---|---|
| Pedir el destino del cuartel | Sin él no se sabe cuándo termina la temporada |
| Hito de cosecha según el destino | 75 en choclo, 85 en ensilaje, 99 en grano |
| Aceptar saltos de 19 a 31 y de 39 a 51 | La escala no usa el 2 ni el 4 |
| Temporada desde la siembra | Va de septiembre a enero según zona y destino |

## 3. Calendario

### Cuándo se siembra

| Zona | Destino | Siembra | Fuente | Confianza |
|---|---|---|---|---|
| Coquimbo a Curicó | Choclo | Precoces fines de agosto a inicios de septiembre; intermedios hasta mediados de noviembre | F3 | Alta |
| Maule y Ñuble | Choclo | Hasta mediados de noviembre | F3 | Alta |
| La Araucanía a Los Lagos | Choclo | Fines de noviembre; solo precoces e intermedios | F3, F8 | Alta |
| Ñuble | Grano | Precoces hasta mediados de noviembre; semitardíos hasta mediados de octubre | F9 | Alta |
| Ñuble | Ensilaje | 20 a 25 de octubre | F14 | Media (1981) |
| Biobío a Malleco | Grano | 6 a 25 de noviembre | F16 | Baja (antigua) |
| La Araucanía | Ensilaje | 30 de octubre a 10 de noviembre | F10 | Media (1987) |

### Cuánto demora

| Etapa | Días | Fuente |
|---|---|---|
| Siembra a emergencia | 9 a 12 | F13 |
| Emergencia a salida de la panoja | 52 a 67 | F13 |
| Salida de la panoja a floración | 13 a 18 | F13 |
| Floración a madurez | 50 a 73 | F13 |
| **Total** | **124 a 170** | F13 |

- **Maíz dulce en La Araucanía:** 75 a 85 días a cosecha los precoces, 85 a 90 los intermedios y 95 a 110 los
  tardíos (F8).
- **Ensilaje en La Araucanía:** 130 a 145 días, y conviene terminar antes de las heladas de mediados de marzo (F10).
- **Grano en Ñuble:** hasta madurez fisiológica, unos 145 días los precoces, 160 los semiprecoces y 165 o más los
  semitardíos (F9).

**Aviso que conviene programar:** si la fecha de siembra más los días del híbrido pasan de la primera helada de otoño
del predio, avisar al momento de crear el cuartel. La fecha de helada la pone cada persona.

## 4. Días grado

**Base 10 °C, contados desde la siembra** (F13). Confianza media: es una tabla de INIA para las variedades cultivadas
en Chile, pero de 1987.

| Etapa | Días grado | Acumulado desde la siembra |
|---|---|---|
| Siembra a emergencia | 60 | 60 |
| Emergencia a salida de la panoja | 350 a 550 | 410 a 610 |
| Salida de la panoja a floración | 130 a 160 | 540 a 770 |
| Floración a madurez | 500 a 600 | 1.040 a 1.370 |

- El acumulado es una suma hecha aquí. El rango es ancho porque junta híbridos precoces y tardíos: la app debe mostrar
  una ventana, no un día.
- El Boletín de INIA de 2014 confirma la base de 10 °C, pero cuenta desde la emergencia (F2). La diferencia es chica,
  unos 60 días grado; hay que elegir una y no mezclarlas.
- Un resumen de una tesis de Talca da 638 a 764 días grado a floración en maíz para ensilaje. No se abrió, así que
  solo sirve para ver que calza con la tabla.
- **Con la base de 5 °C de la app el cálculo no sirve**: sumaría días en que el maíz no crece.

## 5. Heladas, calor y agua

| Situación | Valor | Fuente | Confianza |
|---|---|---|---|
| Suelo para sembrar | 12 °C como mínimo; mejor 15 a 20 °C | F3, F16 | Alta |
| Suelo demasiado caliente | Más de 28 °C daña la germinación | F3 | Media |
| Aire, después de emerger | Tolera hasta 7 °C; mejor 25 a 30 °C | F4, F13 | Media |
| Helada en planta chica | Bajo 0 °C se pierden plantas | F4 | Media |
| Helada antes de cosecha | Daña las hojas; en ensilaje baja la calidad | F4, F10 | Media |
| Calor en floración | Más de 35 °C mata el polen | F2, F4 | Alta |
| Agua en la temporada (maíz dulce) | 600 a 700 mm | F8 | Media |

- **La flor es el momento crítico.** El polen vive horas y el pelo recibe polen hasta 7 días. Falta de agua o calor
  en esos días deja mazorcas con pocos granos (F2).
- **Último riego:** hasta la madurez fisiológica. Después del grano pastoso, la sequía casi no afecta el rendimiento
  (F13).
- **Aviso de helada propuesto:** 0 °C desde la emergencia hasta el 87 (supuesto), con más urgencia desde el 15.
  Las fuentes chilenas no dan una temperatura exacta de muerte; las de abajo son de Estados Unidos.

**Cuánto frío mata la planta** (Estados Unidos; confianza media, porque cada universidad da su propio límite):

| Estado | Daño | Fuente |
|---|---|---|
| 09 a 14 | El punto de crecimiento está bajo tierra: suele rebrotar entre 0 y −2,2 °C | F23, F24 |
| 09 a 14 | Más de 2 horas bajo −2,2 °C puede matarla | F23 |
| 15 en adelante | El punto de crecimiento sale del suelo: 2 horas de helada pueden matarla | F23 |
| Antes de 87 | Helada que mata: 0 °C por 4 horas, o −2,2 °C por minutos | F25 |
| Desde 87 | El grano ya no pierde peso | F25, F26 |

**Cuánto se pierde si la helada daña hojas y tallo antes de madurar** (F25, confianza media):

| Grano | Pérdida en ensilaje | Pérdida en grano |
|---|---|---|
| Pastoso (R4, cerca de 85) | 30 % | 66 % |
| Dentado (R5) | 21 % | 55 % |
| Mitad de la leche consumida | 5 % | 10 % |
| Maduro (R6, 87) | 0 % | 0 % |

Por eso el aviso de helada de otoño importa hasta el 87 y después se puede apagar.

Después de una helada en planta chica hay que **esperar unos días** antes de decidir si se resiembra: el centro del
tallo sano se ve firme y blanco; dañado, aguado y café (F24).

## 6. Variedades

En maíz se siembran **híbridos** que cambian cada pocos años. Los que nombran las fuentes de grano y ensilaje son de los
años 80 y 90 y casi no se venden hoy: no conviene cargarlos. Lo que sí sirve es la **precocidad**.

| Grupo | Siembra a cosecha | Rendimiento en grano | Fuente | Confianza |
|---|---|---|---|---|
| Precoz | 120 a 140 días | 60 a 90 qqm/ha | F13 | Media en días, baja en kilos |
| Semiprecoz | 140 a 160 días | 90 a 110 qqm/ha | F13 | Media en días, baja en kilos |
| Semitardío | 160 a 180 días | 110 a 140 qqm/ha | F13 | Media en días, baja en kilos |
| Tardío | 180 a 190 días | 140 a 160 qqm/ha | F13 | Media en días, baja en kilos |

Los kilos son de 1987 y hoy se superan. En Ñuble el potencial informado llega a 180 a 200 qqm/ha (F9).

**Maíz dulce nombrado por INIA para La Araucanía (F8):**

| Grupo | Variedades |
|---|---|
| 75 a 85 días | T-5005, Jubilee, Cacique, Pehuén, GH-6055, Kooper |
| 85 a 90 días | Calbuco, Torino, Caiquén, Butter 600, GSS-3951 |

La app debería dejar escribir el híbrido a mano y pedir la precocidad de una lista.

## 7. Mediciones

| Medición | Cómo | Cuándo | Fuente |
|---|---|---|---|
| Plantas por hectárea | Plantas en 10 m de hilera × 1.000 ÷ distancia entre hileras en metros | 11 a 16 | F3 |
| Plantas cortadas | Porcentaje sobre 100 plantas | 09 a 16 | F5 |
| Fecha de medio pelo | Día en que la mitad de las plantas tiene pelo | 63 a 65 | F11 |
| Mazorcas por planta | Contar en 10 plantas seguidas | 75 a 87 | Supuesto |
| Granos por mazorca | Hileras de grano × granos por hilera, en 5 a 10 mazorcas | 75 a 87 | Supuesto |
| Peso de 100 granos | Pesar 100 granos secos | 99 | F19 |
| Humedad del grano | Con medidor | Desde 87 | F15 |
| Materia seca de la planta | Pesar una muestra picada antes y después de secarla | 83 a 87 | F11, F12 |

Ejemplo de INIA: 30 plantas en 10 m, con hileras a 0,7 m, son 42.857 plantas por hectárea (F3).

**La fecha de medio pelo es la que más rinde anotar:** desde ella se cuentan los días al ensilaje.

## 8. Rendimiento

### Densidad de referencia (plantas por hectárea a cosecha)

| Destino | Plantas | Fuente |
|---|---|---|
| Choclero tardío | 40.000 a 45.000 | F3 |
| Choclero intermedio | 50.000 a 55.000 | F3 |
| Choclero precoz | 60.000 a 65.000 | F3 |
| Dulce | 70.000 a 80.000 | F3 |
| Ensilaje | 85.000 a 90.000 | F12 |

### Grano

**Toneladas por hectárea = plantas por hectárea × mazorcas por planta × granos por mazorca × peso de 100 granos (g)
÷ 100.000.000**

La fórmula es supuesta, pero calza con un ensayo de El Carmen, Ñuble, con unas 102.500 plantas por hectárea (F19).
Los valores se leyeron de un gráfico, así que son aproximados, y se supuso una mazorca por planta:

| Nitrógeno (kg/ha) | Granos por mazorca | Peso de 100 granos | Calculado | Medido |
|---|---|---|---|---|
| 260 | 525 | 27 g | 14,5 t/ha | 14,3 t/ha |
| 360 | 600 | 29 g | 17,8 t/ha | 17,5 t/ha |
| 420 | 690 | 31,5 g | 22,3 t/ha | 21,7 t/ha |

- Es **un** híbrido en **una** temporada, con riego y mucha fertilización. No es una meta ni una recomendación de dosis.
- La cuaja fija de 80 % de la app no se usa: en maíz se cuentan granos, no flores.
- Para comparar, todo se lleva a la misma humedad: el grano se guarda cerca de 15 % (F15) y la tesis usa 14 % (F19).

### Ensilaje

| Zona | Materia seca | Fuente | Confianza |
|---|---|---|---|
| La Araucanía | 9 a 24 t/ha según el año; meta económica, 18 | F10 | Media (1987) |
| Ñuble | 17,4 a 22,8 t/ha | F14 | Media (1981) |
| Región Metropolitana | 16,5 a 26,3 t/ha | F12 | Media (1993) |

**Cuándo cortar.** La planta entera se va secando así (F11):

| Grano | Materia seca de la planta |
|---|---|
| Acuoso | 22 % |
| Lechoso a pastoso | 26 % |
| **Pastoso** | **32 %** |
| Pasta dura | 37,5 % |
| Dentado | 47 % |
| Maduro | 54 % |

- **Meta: 30 a 35 %.** Bajo 30 % escurre jugo y se pierde alimento; sobre 38 % cuesta compactar (F11, F12).
- **Aviso:** revisar desde los 50 días después de medio pelo; el corte suele caer entre 50 y 55 días (F11).
- El error común es cortar verde: en lecherías de la Región Metropolitana el promedio fue 28,6 % (F11).

### Choclo

Maíz dulce: 20 a 30 t/ha con chala. En dos ensayos de La Araucanía en 2020-21 se obtuvo 32,2 t/ha en Vilcún y
34,7 en Maquehue (F8). La ventana de cosecha es corta: se busca grano con 70 a 75 % de agua (F7).

## 9. Plagas y enfermedades

La app nunca recomienda productos: muestra qué mirar y cuándo conviene pedir ayuda.

**Ya están en la app y aplican:** pulgones, trips, arañita bimaculada, gusano blanco, pololo café y burrito de bandas
blancas. **Ya pedidas en otras fichas:** gusanos cortadores ([frutilla](frutilla.md)) y gusano alambre
([papa](papa.md)). En maíz los pulgones importan sobre todo porque llevan virus (F6).

### Faltan en la app

| Nombre | Qué se ve | Cuándo | Fuente | Prioridad |
|---|---|---|---|---|
| Gusano del choclo (*Helicoverpa zea*) | Huevos en el pelo; larva que come la punta de la mazorca | 61 a 75 | F5 | Alta |
| Gusano barrenador (*Elasmopalpus lignosellus*) | Hoja del centro seca, hoyo al nivel del suelo y tubo de seda con tierra | 09 a 14, con calor | F5 | Alta |
| Fusariosis (*Fusarium* spp.) | Pudrición rosada en raíz, caña o mazorca | 75 a 99 | F6, F17 | Alta |
| Carbón común (*Ustilago maydis*) | Tumores blanco grisáceos que sueltan polvo negro | 31 a 85 | F6, F18 | Media |
| Carbón de la panoja (*Sphacelotheca reiliana*) | Panoja o mazorca convertida en masa negra | 55 a 75 | F6 | Media |
| Tizón de la hoja (*Helminthosporium* spp.) | Manchas secas y alargadas | 31 a 85 | F6 | Media |
| Roya común (*Puccinia sorghi*) | Puntos café rojizos que sueltan polvo | 31 a 85 | F6 | Baja |
| Mosaico enano del maíz (virus) | Hojas moteadas y plantas bajas | 14 a 59 | F6 | Media |
| Mosca del choclo (*Euxesta* sp.) | Larvas blancas en la punta de la mazorca | 63 a 75 | F5 | Baja |

Los códigos de «Cuándo» son supuestos, sacados de la descripción de cada fuente.

**Cuidado con la fusariosis:** el grano enfermo puede ser tóxico para los animales (F6). La app debe decirlo si el
destino es ensilaje o grano.

### Umbrales

| Plaga | Límite | Fuente | Confianza |
|---|---|---|---|
| Gusanos cortadores | Cerca de 2 % de plantas cortadas | F5, F8 | Alta |
| Gusanos cortadores (trampa de luz) | 5 o más adultos por trampa pueden anunciar daño | F21 | Media |
| Gusano del choclo | No hay límite publicado; revisar desde que sale el pelo | F5 | — |

**Dónde mirar primero:** potreros que vienen de pradera con leguminosas o con muchas malezas tienen más cortadores
(F5).

## 10. Contradicciones, lo que falta y qué programar

### Las fuentes no coinciden

- **Suelo mínimo para germinar:** 12 °C según dos fuentes (F3, F16), 8 °C en otra (F13) y 6 °C citado para La Araucanía
  (F10). Propuesta: 12 °C para recomendar la siembra; los otros son el límite en que apenas germina.
- **Humedad en la madurez fisiológica:** 33 a 35 % (F13) o 37 a 38 % (F15). Mejor guiarse por el punto negro.
- **Cuántos días dura cada grupo:** en Ñuble los precoces tardan 130 a 140 días en ensilaje (F14) y unos 145 a madurez
  fisiológica (F9). No es la misma meta: no comparar entre destinos.

### Falta

- Temperatura de muerte por helada medida en Chile.
- Híbridos que se venden hoy en Chile, con su precocidad.
- Fechas de siembra y rendimiento de grano medidos al sur de Biobío.
- Malezas: hay un capítulo de INIA revisado solo en parte (F22). La lista incluye maicillo, chamico, hualcacho y chufa.
  Una fuente antigua pide mantener limpio entre los 20 y 40 días desde la emergencia (F16).
- Situación oficial en Chile del gusano cogollero (*Spodoptera frugiperda*): no se encontró una fuente vigente del SAG.
  No afirmar nada en la app.

### Para medir en terreno

1. Anotar siembra, emergencia, medio pelo y cosecha durante dos temporadas, para ajustar los días grado a la zona.
2. En 10 mazorcas por cuartel, contar granos y comparar el cálculo con los kilos reales.
3. En ensilaje, medir la materia seca a los 45, 50 y 55 días desde medio pelo.

### Para programar, por orden

1. Escala de 46 estados, con saltos permitidos de 1 a 3 y de 3 a 5.
2. Destino, fecha de siembra y precocidad al crear el cuartel.
3. Días grado con base 10 °C desde la siembra.
4. Aviso de ensilaje desde los 50 días después de medio pelo.
5. Aviso de siembra (suelo bajo 12 °C), de helada y de calor sobre 35 °C en floración.
6. Rendimiento por mazorcas y granos.
7. Fichas de sanidad que faltan y el límite de 2 % de plantas cortadas.

## 11. Fuentes

Consultadas el 2026-12-28.

| N.º | Autor, año y título | Enlace | ¿Se abrió? | Zona |
|---|---|---|---|---|
| F1 | Meier (ed.), 2001. Monografía BBCH: maíz (Weber y Bleiholder 1990; Lancashire et al. 1991) | [PDF](https://www.masaf.gov.it/flex/AppData/WebLive/Agrometeo/MIEPFY800/BBCHengl2001.pdf) | Sí | General |
| F2 | Saavedra, 2014. Clasificación, germinación y desarrollo. INIA, Boletín 303 | [PDF](https://biblioteca.inia.cl/server/api/core/bitstreams/c8bbe2cd-d220-41a9-aaa0-78dd27ed5f73/content) | Sí | Chile |
| F3 | Saavedra, 2014. Siembra: época y población. INIA, Boletín 303 | [PDF](https://biblioteca.inia.cl/server/api/core/bitstreams/f94d3e05-70f0-48d6-a696-5f0063dbf92c/content) | Sí | Coquimbo a Los Lagos |
| F4 | Saavedra, 2014. Suelo y clima. INIA, Boletín 303 | [PDF](https://biblioteca.inia.cl/server/api/core/bitstreams/27bac12f-448b-4886-af2e-35cfff14764a/content) | Sí | Chile |
| F5 | Estay, 2014. Plagas. INIA, Boletín 303 | [PDF](https://biblioteca.inia.cl/server/api/core/bitstreams/17b59302-df09-4206-adeb-32383bc1a76d/content) | Sí | Chile |
| F6 | Sepúlveda, 2014. Enfermedades. INIA, Boletín 303 | [PDF](https://biblioteca.inia.cl/server/api/core/bitstreams/eca13e01-d950-421e-8839-05becaaae865/content) | Sí | Chile |
| F7 | Saavedra, 2014. Cosecha y poscosecha. INIA, Boletín 303 | [PDF](https://biblioteca.inia.cl/server/api/core/bitstreams/1b06b9b3-a842-4b5f-a9a6-99b6d98161ab/content) | Sí | Chile |
| F8 | Saavedra y otros, 2021. Maíz dulce en La Araucanía. INIA, Informativo 148 | [PDF](https://biblioteca.inia.cl/server/api/core/bitstreams/772e4cac-3c9a-4a03-a5f3-33e0d87a52d0/content) | Sí | La Araucanía |
| F9 | INIA, Agricultura de la nueva Región de Ñuble. Libro 39, capítulo 6 | [PDF](https://biblioteca.inia.cl/server/api/core/bitstreams/c6ee348b-4ccd-4402-a8e6-24ff7c4d443c/content) | Sí | Ñuble |
| F10 | Contreras y Romero, 1987. Maíz forrajero en la IX Región. INIA | [PDF](https://biblioteca.inia.cl/server/api/core/bitstreams/94745f67-d954-4b1b-9bc9-3ccadac6459b/content) | Sí | La Araucanía |
| F11 | Ruiz. Humedad de la planta de maíz para ensilaje. IPA La Platina 68 | [PDF](https://biblioteca.inia.cl/server/api/core/bitstreams/17a9ea26-b863-4c57-8187-b91af4c07e33/content) | Sí | Región Metropolitana |
| F12 | Ruiz y Arias. Lo mejor en maíces para ensilaje. IPA La Platina | [PDF](https://biblioteca.inia.cl/server/api/core/bitstreams/c96a7cd3-a583-4468-85eb-07a6826bcf27/content) | Sí | Región Metropolitana |
| F13 | Villaseca y Novoa, 1987. Requerimientos de suelo y clima del maíz. IPA La Platina 43 | [PDF](https://biblioteca.inia.cl/server/api/core/bitstreams/03d96e63-8722-4f91-a76f-9e16c67d5a34/content) | Sí | Chile |
| F14 | Becerra, 1981. Ensilaje de maíz para ganado lechero. INIA Quilamapu | [PDF](https://biblioteca.inia.cl/server/api/core/bitstreams/a3481eb9-1b56-4f0b-bd93-6d5dbd46db0e/content) | Sí | Ñuble |
| F15 | Paratori y Saldías. Cosecha, secado y almacenaje del maíz. IPA La Platina 9 | [PDF](https://biblioteca.inia.cl/server/api/core/bitstreams/85784893-ccca-45c2-8c10-43449504b19d/content) | Sí | Chile central |
| F16 | Paratori. ¿Va a sembrar maíz? IPA La Platina | [PDF](https://biblioteca.inia.cl/server/api/core/bitstreams/4e4ecad3-fd38-4907-a8e0-5c8856bb70ca/content) | Sí | Aconcagua a Malleco |
| F17 | Sepúlveda, 2016. Fusariosis del maíz. INIA, Ficha 9 | [PDF](https://biblioteca.inia.cl/server/api/core/bitstreams/90e5f36c-c368-43eb-be09-e30b79934df0/content) | Sí | Chile |
| F18 | Sepúlveda, 2016. Carbón común del maíz. INIA, Ficha 8 | [PDF](https://biblioteca.inia.cl/server/api/core/bitstreams/092f25d8-d63b-461e-83b9-6a84e1c673d1/content) | Sí | Chile |
| F19 | Garrido, 2025. Tesis sobre dosis de nitrógeno en maíz. Universidad de Concepción | [PDF](https://repositorio.udec.cl/bitstreams/d5f1de9c-fba7-49b8-8387-1b7a45799a2a/download) | Sí | El Carmen, Ñuble |
| F20 | Odepa, 2026. Encuesta de cosecha de cultivos 2025-26 | [Nota](https://www.odepa.gob.cl/publicaciones/noticias/agro-en-la-prensa/ena-cosecha-cultivo-de-trigo-blanco-alcanzo-una-produccion-de-138-millones-de-quintales-metricos-en-el-periodo-2025-2026) | Sí | Chile |
| F21 | Vallejos, 2020. Gusanos cortadores. INIA Remehue, Ficha 114 | [PDF](https://biblioteca.inia.cl/server/api/core/bitstreams/b45efec0-a268-4cae-b83f-eef25fd33e9d/content) | Sí | Los Lagos |
| F22 | INIA, 2014. Manejo de malezas. Boletín 303 | [PDF](https://biblioteca.inia.cl/server/api/core/bitstreams/c07a776b-95a1-41de-a1d1-ebb532b439a5/content) | En parte | Chile |
| F23 | Universidad de Kentucky. Evaluación del daño por helada temprana en maíz (AGR-192) | [PDF](https://publications.ca.uky.edu/sites/publications.ca.uky.edu/files/agr192.pdf) | Sí | Estados Unidos |
| F24 | Universidad de Minnesota, 2021. Daño por helada de primavera en maíz | [Página](https://extension.umn.edu/growing-corn/spring-freeze-injury-corn) | Sí | Estados Unidos |
| F25 | Universidad de Minnesota. Daño por helada temprana de otoño en maíz | [Página](https://extension.umn.edu/growing-corn/early-fall-freeze-injury-corn) | Sí | Estados Unidos |
| F26 | Universidad Estatal de Ohio, 2019. Efecto de heladas tardías en el grano | [Página](https://agcrops.osu.edu/newsletter/corn-newsletter/2019-33/late-season-frost-effects-corn-grain-production-adapted-dr-j) | Sí | Estados Unidos |
