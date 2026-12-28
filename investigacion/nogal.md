# Ficha: nogal (*Juglans regia*)

- **Estado:** en curso. Los estados de INIA, el calendario, las variedades, el rendimiento y la sanidad se pueden
  programar. Falta la escala BBCH: existe, pero no se pudo leer.
- **Última revisión:** 2026-12-28
- **Zona a la que aplica:** Chile, de Coquimbo a La Araucanía. Los datos medidos son sobre todo de
  Metropolitana, O'Higgins y Ñuble.
- **Resumen:** el nogal tiene **flores masculinas y femeninas separadas, que no abren a la vez**. Algunas
  variedades pierden cosecha por falta de polen y otra, Serr, **por exceso**. La nuez está en su mejor calidad
  antes de que se pueda cosechar. Se mide en kilos de nuez seca con cáscara.

Los números F1, F2… remiten a la sección 11. Confianza: **Alta**, **Media** o **Baja** (reglas en
[`PLANTILLA.md`](PLANTILLA.md)). «Supuesto» marca lo deducido aquí.

**Tres palabras que se repiten:** el **amento** es la flor masculina, colgante, que suelta el polen. El
**pelón** es la cubierta verde que envuelve la nuez. La **mariposa** es la parte comestible.

## 1. Identidad

| Campo | Valor | Fuente | Confianza |
|---|---|---|---|
| Clave | `nogal` | app | — |
| Nombre científico | *Juglans regia* | F1 | Alta |
| Tipo | Frutal de nuez, árbol de hoja caduca | F1 | Alta |
| Superficie en Chile | 41.722 ha en 2025; eran 43.328 ha en 2020 | F2 | Alta |
| Lugar entre los frutales | Tercero, con 10,9 % de la superficie | F2 | Alta |
| Variedades principales | Chandler cerca de 85 % y Serr cerca de 10 % | F3, F4 | Media |
| Dónde da la fruta | En la punta del brote del año; en varias variedades, también en brotes laterales | F1 | Alta |
| Portainjerto | Nogal de semilla en más de 97 % de la superficie (2019); también híbridos Paradox | F5 | Media |
| Datos que la app debe pedir | Variedad, **polinizantes**, portainjerto, año de plantación y distancia | — | Supuesto |

F3 cita 46.231 ha en 2022, más que las cifras de F2 para 2020 y 2025. Se usa F2, la más reciente.

## 2. Estados

**[`nogal_estados.csv`](nogal_estados.csv)**: 19 estados en cuatro seguimientos.

| Seguimiento | Estados | Origen | Confianza |
|---|---|---|---|
| Flor masculina | 6 (`MA1` a `MA6`) | INIA, F6 | Alta |
| Yema y flor femenina | 7 (`FE1` a `FE7`) | INIA, F6 | Alta |
| Fruto | 5 (`FR1` a `FR5`) | Armados aquí con F1 y F6 | Supuesto |
| Hojas | 1 (`HO1`, caída) | Armado aquí con F1 | Supuesto |

- Las fechas del archivo son de Serr en O'Higgins (F6), salvo donde dice Chandler (F1).
- INIA solo siguió la planta hasta fruto pequeño. Los estados de fruto se agregaron para cubrir la temporada.
- **Error de la fuente:** F6 usa los códigos de la flor femenina de forma distinta en sus dos cuadros (E1, E2
  y otra vez E1; luego E, E1 y E2). Por eso aquí tienen códigos propios.
- INIA da un estado por alcanzado cuando lo muestra **50 % o más** de la planta (F6).

**Hitos propuestos (supuesto):** `FE2` brotación, `MA5` plena emisión de polen, `FE5` flor femenina receptiva,
`FE7` fruto pequeño, `FR3` madurez fisiológica y `FR4` pelón partido, que marca la cosecha.

**Escala BBCH: falta.** La publicaron Robin y otros en 2024 (F7), de acceso abierto. Su resumen habla de 57
estados, con series separadas para la flor masculina y la femenina. Los dos sitios probados rechazan programas
automáticos, así que no se leyó la tabla. No inventar equivalencias mientras tanto.

### Qué cambia en la app

- Un árbol puede tener amentos secos y flores femeninas recién abiertas. **Un solo estado por cuartel no
  alcanza**; sirve la misma solución que para avellano.
- La regla «sin retroceso» debe aplicarse dentro de cada seguimiento.
- La cosecha va de marzo a fines de abril. Conviene que la temporada parta en **junio** (supuesto); con el 1 de
  abril quedaría partida en dos.

## 3. Calendario esperado

### Serr en la Región de O'Higgins, medido (F6)

Fechas de tres huertos (Graneros, Rengo y Chimbarongo), primaveras de 2005 y 2006.

| Estado | Código | Primera fecha | Última fecha |
|---|---|---|---|
| Amentos empiezan a alargarse | `MA2` | 12 sep | 18 sep |
| Inicio de brotación | `FE2` | 11 sep | 15 sep |
| Hojas en expansión | `FE3` | 18 sep | 23 sep |
| Inicio de emisión de polen | `MA4` | 22 sep | 1 oct |
| Plena emisión de polen | `MA5` | 27 sep | 6 oct |
| Flor femenina antes de ser receptiva | `FE4` | 26 sep | 1 oct |
| Flor femenina receptiva | `FE5` | 1 oct | 9 oct |
| Fin de emisión de polen | `MA6` | 5 oct | 15 oct |
| Flor femenina pasada | `FE6` | 10 oct | 16 oct |
| Fruto pequeño | `FE7` | 20 oct | 24 oct |
| Cosecha (2007) | `FR4` | 8 mar | 10 abr |

Confianza **Alta** para Serr en esa zona. Se dejaron fuera dos fechas que parecen errores de imprenta: 4 de
septiembre para flor receptiva en Graneros y 26 de octubre para flor aún no receptiva en Chimbarongo.

### Floración en Buin, Región Metropolitana (F8)

| Variedad | Polen 1986 | Flor femenina 1986 | Polen 1987 | Flor femenina 1987 |
|---|---|---|---|---|
| Serr | 26 sep a 12 oct | 3 a 22 oct | 17 a 27 sep | 22 sep a 17 oct |
| Vina | 8 a 21 oct | 9 oct a 7 nov | 2 a 16 oct | 12 oct a 9 nov |
| Hartley | 18 a 28 oct | 15 oct a 10 nov | 9 a 18 oct | 12 oct a 1 nov |
| Franquette | 31 oct a 2 nov | 31 oct a 30 nov | 19 oct a 7 nov | 12 oct a 20 nov |

Leído de gráficos, con error de 1 o 2 días. Confianza **Media**. De un año al otro el polen se adelantó 6 a 8
días en la mayoría: **las fechas fijas no bastan para saber si dos variedades coinciden**.

### Chandler y las zonas del sur

| Qué | Fecha | Lugar | Fuente | Confianza |
|---|---|---|---|---|
| Brotación de Serr | 19 a 22 sep | Chillán | F9 | Media |
| Brotación de Chandler | Cerca del 9 oct | Chillán y Angol | F9 | Media |
| Polen de Chandler | 18 oct a 6 nov (2015) | Coihueco, Ñuble | F10 | Media |
| Flor femenina de Chandler | 28 oct a 28 nov (2015) | Coihueco, Ñuble | F10 | Media |
| Cosecha de Serr | Marzo | Región Metropolitana | F9 | Media |
| Cosecha de Serr | Principios de abril | La Araucanía | F9 | Media |
| Cosecha de Chandler | Unos 12 días después que Serr | Metropolitana y Angol | F9 | Media |
| Cosecha de Chandler | Última semana de abril | Coquimbo | F11, gráfico | Baja |

Las fechas de Coihueco son de los árboles que solo recibieron cobre. Para los árboles sin tratar, F10 escribe
que el polen duró hasta el 30 de noviembre, pero con solo 2 días de coincidencia; las dos cosas no calzan.

**Estimar la cosecha:** la nuez madura **135 a 160 días después de la polinización** (F11). Con las fechas de F6
la cosecha llegó a los 168 a 177 días de la flor receptiva. No se contradicen: la cosecha espera a que se parta
el pelón, lo que puede tardar **hasta un mes** más que la madurez (F1).

## 4. Días grado y frío

### Días grado

| Valor | Base | Desde y hasta | Fuente | Confianza |
|---|---|---|---|---|
| 1.300 a 1.700 | 10 °C | Yema hinchada a cosecha | F12 | Media |
| 1.400 a 2.000 | No la indica | Para madurar | F9 | Baja |

Sirven para saber **si un lugar alcanza a madurar nueces**, no para dar una fecha: el rango es muy ancho y no
separa variedades. Coihueco acumula 1.433 al año (F10, sin base indicada). La app usa base 5 °C; aquí es 10 °C.

### Horas de frío (bajo 7 °C)

| Variedad | Horas | Fuente | Confianza |
|---|---|---|---|
| Serr | 400, o 650 | F13; F1 | Se contradicen |
| Chandler | 800; 761 medidas en Río Negro, Argentina | F1, F13; F4 | Alta |
| Franquette | 1.200, o 890 medidas en Río Negro | F1; F4 | Se contradicen |

INIA cuenta el frío desde el 1 de mayo, pero advierte que el árbol recién lo aprovecha cuando perdió la mitad de
las hojas (F13). Con poco frío la brotación es despareja y las nueces salen de tamaños distintos (F13, F4).

## 5. Heladas, lluvia, calor y suelo

| Condición | Efecto | Fuente | Confianza |
|---|---|---|---|
| Menos de −9 °C en invierno | Límite del árbol | F9 | Media |
| Menos de −6 °C en otoño | Límite del árbol | F9 | Media |
| −2 °C en floración | Daña y mata las flores | F12 | Media |
| −1,1 °C con hojas, brotes o nueces nuevas | Empieza el daño | F14 | Media |
| Lluvia o neblina con más de 12 °C en primavera | Riesgo de peste negra | F1 | Media |
| Más de 38 °C | Pierde producción | F12 | Media |
| Agua a 50 cm o menos de la superficie | No prospera | F12 | Alta |

**Propuesta:** avisar en 0 °C desde `FE2` hasta fines de noviembre (supuesto, margen sobre −1,1 °C). Serr brota
unas dos semanas antes que Chandler, así que es la más expuesta.

## 6. Variedades y polinización

| Variedad | Código | Peso de la nuez (g) | Mariposa (% del peso) | Flor en brotes laterales | Brotación | Fuente |
|---|---|---|---|---|---|---|
| Serr | SER | 13,7 | 57 | 55 a 60 % | Temprana | F11 |
| Vina | VIN | 13,1 | 53 | 70 a 75 % | 8 días después de Serr | F11, F9 |
| Chandler | CHA | 14,6 | 49 | 90 % | 15 a 20 días después de Serr | F11, F9 |
| Sunland | SUN | 17,7 | 58 | 80 a 90 % | Temprana | F11, F15 |
| Howard | HOW | falta | 49 | falta | 16 días después de Serr | F9 |
| Hartley | HAR | falta | 46 | 5 a 10 % | Media | F9, F15 |
| Tulare | TUL | falta | 54 | 72 % | Media | F15 |
| Cisco | CIS | falta | 46 | 77 % | 25 días después de Serr | F9, F15 |
| Franquette | FRA | falta | hasta 47 | Hasta 5 % | Tardía | F15 |
| Fernor | FEO | 10 a 12 | 42 a 47 | Alta | Tardía, fines de octubre | F9 |
| Fernette | FET | falta | 48 a 52 | Alta | Tardía | F15 |
| Lara | LAR | 10 a 13 | 45 a 51 | falta | Una semana antes que Franquette | F9, F15 |

Pesos en nuez seca con cáscara. Los de F11 se midieron en Coquimbo; confianza **Media**. El dato de Franquette
es de su selección SS Franquette. El código es una propuesta.

**Para el sur:** las francesas brotan tarde, escapan mejor a la helada y Fernor es poco sensible a peste negra
(F9). En Chile, parte de lo vendido como «Franquette» no lo era (F9, 2004): conviene anotar el vivero.

### Falta de polen y exceso de polen

| Variedad | Problema | Qué hacer | Fuente | Confianza |
|---|---|---|---|---|
| Chandler | El polen se adelanta a la flor femenina | Polinizante Cisco, Franquette o Fernette | F9, F10 | Alta |
| Howard | A veces no coinciden | Polinizante Cisco | F9 | Media |
| Serr | **El exceso de polen bota las flores** | **No plantar polinizantes** | F11, F15, F16 | Alta |
| Fernor | El polen se adelanta | Polinizante Fernette | F9, F15 | Media |

- En Serr el aborto fue de **20 a 78 %** según la temporada y la región (F16, tres temporadas).
- En árboles jóvenes de Serr las dos flores no coinciden; hacia la séptima temporada empiezan a coincidir (F6).
- Las flores con exceso de polen caen pronto. Las que no recibieron polen siguen creciendo unas 3 semanas y caen
  después (F10). La fecha de la caída ayuda a saber la causa.
- Cantidad de polinizantes: 3 a 5 % de los árboles (F4). Confianza **Baja**, es un artículo de prensa.

**Contradicciones:** F4 dice que Serr abre primero la flor femenina; en Chile se midió lo contrario (F6, F8).
F8 (1988) aconsejaba Tehama como polinizante de Serr; F15 y F16 explican por qué hoy no se hace. Se prefieren
las mediciones chilenas y las fuentes más nuevas.

La app podría avisar: Chandler sin polinizante, o Serr con uno al lado.

## 7. Mediciones

| Medición | Unidad | Cómo se toma | Cuándo | Referencia | Fuente | Confianza |
|---|---|---|---|---|---|---|
| Estado de cada seguimiento | % por estado | Mirar el árbol completo; vale el que muestra 50 % o más | Cada semana en primavera | Sección 3 | F6, F10 | Alta |
| Aborto de flores | % | Marcar 8 ramillas por árbol y contar cada semana | `FE5` a un mes después | Chandler 26 a 33 sin buen polen; Serr 20 a 78 | F10, F16 | Media |
| Color del tabique interior | Blanco, amarillo o pardo | Partir nueces; pardo es madurez | Desde febrero (supuesto) | Pardo pálido: punto óptimo | F1, F6 | Alta |
| Pelón partido | % | Contar nueces con el pelón abierto | Cosecha | falta | — | — |
| Peso de la nuez seca | g | Promedio de 100 nueces secas | Cosecha | Sección 6 | F10, F11 | Alta |
| Mariposa | % | Peso de la mariposa ÷ peso de la nuez | Cosecha | 46 a 58 | F11 | Alta |
| Calibre | mm | Diámetro mayor | Cosecha | Más de 30 | F11 | Alta |
| Pulgones por folíolo | n.º | Contar bajo la hoja | Primavera | Desde 15, puede afectar la cosecha | F1 | Media |

**Entre madurez y cosecha no deben pasar más de 20 días** (F6): cada día de atraso oscurece la mariposa. Anotar
las dos fechas, `FR3` y `FR4`, es la medición propia de este cultivo.

## 8. Rendimiento

```text
kg por árbol    = nueces por árbol × peso de la nuez seca (g) ÷ 1000
t por hectárea  = kg por árbol × árboles por hectárea ÷ 1000
t de mariposa   = t por hectárea × mariposa %
```

Es la cuenta que usó F10 para calcular sus kilos por árbol. Siempre **peso seco**: recién cosechada, la nuez trae
30 a 40 % de humedad, y se seca hasta cerca de 8 % (F1).

**La cuaja de 80 % que usa la app sí aparece en nogal**, pero como meta: una buena cosecha pide que 80 de cada
100 flores lleguen a nuez (F16, F17). En años malos queda mucho menos, sobre todo en Serr. No usarla como valor
fijo; si se parte desde la flor, descontar el aborto medido.

### Rendimiento con cáscara, por edad

| Año del huerto | Meta de un huerto intensivo (F1) | Serr en Choapa, 204 árboles/ha (F11) | Vina en Choapa (F11) |
|---|---|---|---|
| 2 | 0 a 0,15 t/ha | — | — |
| 3 | 0,3 a 1,3 | — | — |
| 4 | 1,2 a 3,0 | 0,2 | 0,2 |
| 5 | 3,5 a 5,5 | 1,1 | 1,0 |
| 6 | 6,0 | 2,0 | 2,3 |
| 7 | más de 7,5 | 2,6 | 3,2 |

La meta de F1 es optimista: lo medido fue bastante menos de la mitad. Cuenta «hojas» (temporadas) y F11, años
desde la plantación, así que las filas pueden no calzar del todo.

### Promedio por región, 2022 (F3)

| Región | t/ha |
|---|---|
| Coquimbo | 2,6 |
| Valparaíso | 4,3 |
| Metropolitana | 5,1 |
| O'Higgins | 5,1 |
| Maule | 4,6 |
| Ñuble | 5,4 |
| Biobío | 5,4 |

Confianza **Alta**. Hay huertos densos con más de 8 t/ha. En Coihueco, árboles de Chandler plantados en 2010
dieron unos 7 kg cada uno sin tratar y cerca de 11 con polen aplicado a mano (F10, leído de un gráfico; la
diferencia no fue estadísticamente segura).

Distancias comunes: 7 × 5 m y 8 × 6 m, es decir, 286 y 208 árboles por hectárea (F17).

**Estructuras en la foto:** amento, flor femenina, nuez con pelón, nuez con pelón partido y nuez en el suelo. La
nuez es verde entre hojas verdes y el árbol es alto: una foto **contará de menos** (supuesto).

## 9. Plagas y enfermedades

**Ya tienen ficha en la app; basta asociarlas a nogal:** burrito de la vid, arañita bimaculada, *Phytophthora* y
agalla del cuello (F1, F18). La muerte de ramillas la causa la misma familia de hongos (*Botryosphaeriaceae*) que
el «cancro del arándano» de la app: conviene ampliar esa ficha con los síntomas de abajo.

**Ya pedidas para otros cultivos:** polilla de la manzana, escama de San José, arañita roja europea y
armilariosis (F1, F15, F19). Una ficha sirve para todos.

**Faltan, o hay que ampliar:**

| Nombre | Nombre científico | Tipo | Cómo se reconoce | Época | Fuente |
|---|---|---|---|---|---|
| Peste negra | *Xanthomonas arboricola* pv. *juglandis* | Enfermedad, la principal en el sur | Amentos negros y torcidos; manchas negras y hundidas en el fruto; halo amarillo en hojas | Amentos alargándose a cáscara dura | F18, F20 |
| Muerte de ramillas | *Botryosphaeriaceae*, varias | Enfermedad | Puntas secas, cancros oscuros bajo la corteza, frutos caídos con su pedúnculo | Infecta con humedad alta y más de 10 °C | F21 |
| Necrosis apical (BAN) | Hongos junto a *Xanthomonas* | Enfermedad | Caída de nueces con la punta oscura (supuesto por el nombre) | Fruto en crecimiento (supuesto) | F1 |
| Polilla del algarrobo o de la nuez | *Apomyelois ceratoniae* | Plaga | Larva rosada con seda y fecas dentro de la nuez; a veces más de una | Pelón abierto, bodega | F1, F22 |
| Pulgón del nogal | *Chromaphis juglandicola* | Plaga | Pulgón amarillo bajo la hoja; mielecilla brillante y fumagina | Nov a mar | F1 |
| Escama morada | *Lepidosaphes ulmi* | Plaga | Escamas sobre la ramilla | falta | F19 |
| Minador del nogal | *Caloptilia* sp. | Plaga menor | Galerías en la hoja | falta | F19 |
| Erinosis | *Eriophyes erineus* | Plaga menor | Agallas en la lámina de la hoja | falta | F15 |

**Problemas sin parásito**, útiles como ficha: aborto por exceso de polen, golpe de sol en la nuez y mariposa
arrugada («puntas chupadas»), que en Chandler se asocia a brotes que compiten con la fruta (F1).

**Benéfico para la guía:** la avispa *Trioxys pallidus*, introducida en Chile, controla bien al pulgón del nogal.
Los pulgones parasitados son buena señal (F1, F19).

### Peste negra: cuándo mirar

- Puede quitar más de la mitad de la cosecha (F18). De Coquimbo a la Metropolitana es esporádica; **hacia el sur
  es más frecuente y a veces grave** (F1).
- Necesita tejido mojado. La temperatura de riesgo cambia según la fuente: más de 12 °C (F1), 15 a 25 °C (F18) o
  más de 18 °C (F23). **Propuesta:** avisar con lluvia y más de 12 °C desde `MA2` hasta `FR2`
  (cáscara dura; en Chandler, fines de diciembre a inicios de enero, F1).
- Las heladas la empeoran, porque abren heridas pequeñas (F20). Las variedades que brotan temprano sufren más.

### Polillas

- En nogal hay dos polillas y se confunden las larvas. Cada una pide **su propia trampa** (F22).
- La polilla de la manzana vuela desde fines de septiembre. Trampas desde mediados de septiembre, en lo alto del
  árbol (F1).
- **No programar cuándo tratar.** Las fuentes chilenas usan bases distintas (10 °C, 11,2 °C y 11,5 °C) y puntos
  de partida distintos. Una avisa que pocas capturas **no** aseguran que no haya ataque (F15).
- Recoger las nueces que quedan tras la cosecha corta el ciclo de la polilla de la nuez (F22).

**Falta:** umbrales para el resto. El de pulgón (15 por folíolo) es el único encontrado.

## 10. Contradicciones, lo que falta y qué programar

**Contradicciones:** superficie (sección 1), códigos de la flor femenina (2), frío de Serr y Franquette (4), qué
flor de Serr abre primero y su polinizante (6), temperatura de la peste negra y base de la polilla (9).

**Falta:** tabla BBCH, fechas medidas de Chandler por varias temporadas, nueces por árbol según edad, peso de la
nuez en variedades francesas en Chile y umbrales de plagas.

**Para revisar en terreno:** en 3 árboles, marcar 8 ramillas en octubre y contar sus flores; volver a contar un
mes después. Con eso se sabe la cuaja propia y si la caída fue temprana (exceso de polen) o tardía (falta).

**Para programar, por orden de respaldo**

1. Seguimientos separados, con `nogal_estados.csv`; la misma pieza que para avellano.
2. Variedades y avisos de polinizante, con la regla inversa para Serr.
3. Registro de madurez y de pelón partido, con aviso a los 20 días.
4. Fichas de sanidad; primero peste negra.
5. Alertas de helada y de lluvia en primavera.
6. Rendimiento desde nueces contadas y peso seco, marcado como «estimación».

No programar todavía: BBCH, fecha de cosecha por días grado ni momento de tratar polillas.

## 11. Fuentes

Consultadas el 2026-12-27 y el 2026-12-28.

| N.º | Autor, año y título | Enlace | ¿Se abrió? | Zona |
|---|---|---|---|---|
| F1 | Lemus y otros, sin fecha impresa (cita datos de 2020). Manual de manejos productivos del nogal en Chile | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/8a468b3f-b5e2-4dd7-a5c6-7ebe2a3a7443/content) | Sí, en parte | Chile |
| F2 | Odepa, 2026. Boletín de fruta, marzo | [Odepa](https://www.odepa.gob.cl/publicaciones/boletines/boletin-de-fruta-marzo2026) | Sí | Chile |
| F3 | Lemus y Lobos, 2024. Antecedentes del nogal (Boletín 495) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/1a20f9ec-58a7-44db-aae4-207d4d7a9934/content) | Sí | Chile |
| F4 | PortalFrutícola, 2026. Dos artículos: polinización y horas de frío del nogal | [Polinización](https://www.portalfruticola.com/noticias/2026/05/18/polinizacion-del-nogal/), [frío](https://www.portalfruticola.com/noticias/2026/09/30/nogales/) | Sí; es prensa | Chile y Argentina |
| F5 | Lemus y Osorio, 2019. Los desafíos para el nogal en Chile | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/324f1b17-9472-4962-9060-b2e50b4bd094/content) | Sí | Chile |
| F6 | Donoso y otros, 2007. Comportamiento fenológico del nogal en tres localidades (Informativo 12) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/19878a6d-147d-4c2c-82b8-c3f306037166/content) | Sí | O'Higgins |
| F7 | Robin y otros, 2024. Escala BBCH del nogal (*Horticulturae* 10, 402) | [Artículo](https://doi.org/10.3390/horticulturae10040402) | **No**; solo resumen | Francia |
| F8 | Lemus, Muñoz y Valenzuela, 1988. Hábitos de floración de variedades californianas | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/9d19a6cc-1b2d-4e4b-b6d5-75d360efee15/content) | Sí | Metropolitana |
| F9 | Joublan, 2004. El nogal en el sur de Chile | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/5e923518-75c8-4d76-965c-3676b66830c0/content) | Sí | Maule a La Araucanía |
| F10 | Santis, 2019. Tesis, Universidad de Concepción: cianamida y polen en nogal Chandler, temporada 2015-16 | [UdeC](https://repositorio.udec.cl/bitstreams/650c6eb2-b0d8-4ef0-b58d-de88f30f8773/download) | Sí | Ñuble |
| F11 | Ibacache y Rojas, 2002. Variedades de nogal (Informativo 13) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/cc38ba1a-0e31-4a3f-916a-e1647d41891a/content) | Sí | Coquimbo |
| F12 | Villaseca, 2007. El nogal, una especie exigente en suelo y clima | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/52f73d03-805b-4dac-acca-f242d520f750/content) | Sí | Metropolitana |
| F13 | Lobos, 2020. Cómo uniformar la brotación (Ficha 65) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/815c33b7-9f05-45e7-8b62-685cb775cfe5/content) | Sí | Norte y centro |
| F14 | Connell, Universidad de California. Microclima y protección contra heladas en nogal | [UC](https://ccfruitandnuts.ucanr.edu/sites/default/files/2019-01/296889.pdf) | Sí | California |
| F15 | Lemus (editor), 2001. El nogal en Chile (Libro INIA 6) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/20b5731b-2376-44d2-bcd5-5aecb107609c/content) | Sí, en parte | Chile |
| F16 | Lemus y González, 2008. Control químico del aborto por exceso de polen | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/8b5f9f9e-bacc-446e-9a12-19194d04899d/content) | Sí | Valparaíso a O'Higgins |
| F17 | Lemus, 2022. El cultivo del nogal (Boletín 454, capítulo 2) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/7f5104e4-6fe5-4152-ae01-02112af0b314/content) | Sí | Chile |
| F18 | INIA, 2022. Manual del manejo orgánico del nogal (Boletín 454) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/0ceeffcd-f028-46b5-b57f-853e55897fcb/content) | Sí, en parte | Metropolitana |
| F19 | Salas, 2017. Guía de campo de plagas del nogal (Boletín 353) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/f6b52d60-6a38-4ec8-86ca-cb123b371895/content) | Sí | Coquimbo |
| F20 | Millas y France, 2017. Peste negra del nogal (Ficha 62) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/0246442c-b1c8-4e7e-a722-75219cc38c87/content) | Sí | Chile |
| F21 | Soto y otros, 2021. Enfermedades de la madera y productividad en nogal | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/a8783388-3707-4a08-a91f-2e663c8abb9c/content) | Sí, en parte | Zona central |
| F22 | Salas, 2017. Polilla del algarrobo o de la nuez (Ficha 27) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/f9a23d5e-2eef-4745-bba6-0b9242a16a9b/content) | Sí | Coquimbo a O'Higgins |
| F23 | Torres, 2016. Bacteriosis del nogal o peste negra (Ficha 9) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/1f53768a-a7c1-4596-89e5-19bf9726fcd7/content) | Sí | Zona central |
