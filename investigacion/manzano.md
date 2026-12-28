# Ficha: manzano (*Malus domestica*)

- **Estado:** en curso. Escala BBCH, heladas, días de flor a cosecha, polinización y sanidad se pueden
  programar. Días grado y calendario sirven como valores iniciales.
- **Última revisión:** 2026-12-28
- **Zona a la que aplica:** Chile centro-sur, sobre todo O'Higgins, Maule y Ñuble; sanidad, también La Araucanía
  y Osorno.
- **Resumen:** es el cultivo mejor respaldado hasta ahora: escala oficial, días grado medidos en Maule y datos de
  plagas del sur. Su diferencia principal es que **produce demasiados frutos y hay que ralear**: el dato que manda
  es cuántos se dejan por árbol, no cuántas flores cuajan.

Los números F1, F2… remiten a la sección 11. Confianza: **Alta**, **Media** o **Baja** (reglas en
[`PLANTILLA.md`](PLANTILLA.md)). «Supuesto» marca lo deducido aquí.

## 1. Identidad

| Campo | Valor | Fuente | Confianza |
|---|---|---|---|
| Clave | `manzano` | app | — |
| Nombre científico | *Malus domestica* | F1 | Alta |
| Tipo | Frutal de pepita, árbol caduco | F1 | Alta |
| Superficie en Chile | 24.962 ha en 2025; eran 32.314 ha en 2020 | F2 | Alta |
| Lugar entre los frutales | Sexto, con 6,5 % de la superficie; va en baja | F2 | Alta |
| Región principal | Maule, cerca de 60 % (2019) | F3 | Alta |
| Datos que la app debe pedir | Variedad, **portainjerto**, polinizante, año y **diámetro del tronco** | F4, F5 | Alta |

El portainjerto cambia el tamaño del árbol, la producción y la resistencia al pulgón lanígero (F4, F6).

## 2. Escala BBCH

Escala completa, con nombres propios y los hitos marcados: **[`manzano_bbch.csv`](manzano_bbch.csv)**
(48 estados). Fuente: frutales de pepita, Meier et al. (1994), en la monografía BBCH (F1). Confianza alta. La misma
escala sirve para **peral**.

- No usa los estadios 2 y 4, y **no tiene 891 a 899**.
- **74 es el «estado T»:** fruto de hasta 40 mm, donde la base y el pedúnculo forman una T.
- **87 es «listo para cosecha»** y 89, «listo para comer». La cosecha se registra en 87.

**Hitos para informes y pronóstico:** 53 puntas verdes, 57 botón rosado, 61 inicio de flor, 65 plena flor, 69 fin de
flor, 74 estado T, 81 inicio de color y 87 listo para cosecha.

**Hojas y flores avanzan a la vez.** Un árbol en 57 puede tener sus hojas en 11 o 15. Como en cerezo, conviene
usar 0, 5, 6, 7, 8 y 9 como estado principal y anotar hojas y brotes (1 y 3) aparte.

## 3. Calendario esperado

| Variedad | Plena flor | Cosecha | Lugar | Fuente | Confianza |
|---|---|---|---|---|---|
| Gala y Royal Gala | Fin de septiembre | 1.ª a 3.ª semana de febrero | Llano central | F7, F13 | Media |
| Braeburn | Cerca del 21 sep | Abril; a veces mayo | Llano central | F7 | Media |
| Cripps Pink (Pink Lady) | Cerca del 21 sep | Abril | Llano central | F7 | Media |
| Fuji | Cerca del 8 oct | Fin de marzo e inicio de abril | Llano central | F7 | Media |
| 15 variedades, sobre todo rojas y Granny Smith | Última semana sep a primera oct | Última semana feb a primera quincena abr | Cauquenes, 1983 a 1988 | F8 | Alta |

Las fechas de F7 son de floración, sin precisar si es plena flor. En Cauquenes la yema hinchada empezó entre el
26 y el 29 de agosto (F8).

### Días de plena flor a cosecha

Es la forma más práctica de estimar la cosecha: basta anotar la fecha de 65.

| Variedad | Días | Firmeza (libras) | Azúcar (°Brix) | Almidón (1 a 6) |
|---|---|---|---|---|
| Royal Gala | 125 | 16 a 20 | más de 12 | 2 a 3 |
| Scarlet, Red Chief y Red King Oregon | 145 | 14 a 18 | más de 11 | 2 a 3 |
| Red Delicious | 150 | 14 a 18 | más de 11 | 2 a 3 |
| Granny Smith | 160 | 15 a 20 | más de 10 | 1,8 a 2 |
| Braeburn | 180 | 15 a 18 | más de 12 | 2 a 3 |
| Fuji | 190 | 15 a 18 | más de 13 | 3 a 4 |
| Cripps Pink (Pink Lady) | 200 | 16 a 18 | más de 13 | 2 a 3 |

Fuente: Centro de Pomáceas, Universidad de Talca, publicado en F9. Confianza **Alta** para la zona central. Al
cruzarlo con las fechas de F7 calza bien en Gala, Fuji y Pink Lady; en Braeburn da unos días antes de abril.

**La temporada no debe partir el 1 de abril:** Fuji, Braeburn y Pink Lady se cosechan justo entonces. Conviene
partir el **1 de junio** (supuesto).

**Falta:** fechas medidas de Biobío al sur y de los últimos 20 años.

## 4. Días grado y frío

### Días grado, base 10 °C

Medidos en Cauquenes entre 1983 y 1988, **desde yema hinchada** (F8):

| Variedad | Inicio de flor | Fin de flor | Madurez |
|---|---|---|---|
| Granny Smith | 15 | 72 | 1.610 ± 130 |
| Red King Oregon | 24 | 118 | 1.414 ± 229 |
| Richared Delicious | 21 | 115 | 1.408 ± 117 |
| Red Chief Spur | 21 | 100 | 1.356 ± 220 |
| Golden Spur | 24 | 107 | 1.244 ± 187 |
| Promedio de 15 variedades | 21 | 102 | 1.307 ± 260 |

- Confianza **Media**: son cinco temporadas en Maule, pero antiguas, y el margen de error a madurez es amplio
  (130 a 230 días grado). **Para cosecha es mejor usar los días desde plena flor.**
- **Cambios que esto pide en la app:** base **10 °C**, no 5 °C, y contar desde la yema hinchada (51) del cuartel.
- No hay valores de Gala, Fuji ni Pink Lady. **Falta.**
- El mismo boletín da 116 a 150 días grado «a plena flor» en otro cuadro. No calza con el de arriba, donde la flor
  termina con 102: parece contar desde otra fecha, que no indica. No usar ese dato.

### Frío invernal

| Dato | Horas bajo 7 °C | Fuente | Confianza |
|---|---|---|---|
| Recomendación general | 900 a 1.100 | F7 | Media |
| Lo que necesitaron 15 variedades en Cauquenes | 665 a 718 | F8 | Media |

**Contradicción:** lo medido en Cauquenes es bastante menos que la recomendación. Granny Smith necesita menos frío
que las rojas según F7, pero en F8 casi no hay diferencia. Con poco frío la floración se atrasa y se alarga, y
en un mismo árbol se ven desde botones hasta frutos pequeños (F7).

## 5. Heladas, lluvia y calor

Temperatura que daña el 10 % y el 90 % de las yemas en 30 minutos (F10, datos de EE. UU.; se convirtió de °F a °C).

| Estado | BBCH (supuesto) | Daña 10 % | Daña 90 % |
|---|---|---|---|
| Punta plateada | 52 | −9,4 °C | −16,7 °C |
| Puntas verdes | 53 | −7,8 °C | −12,2 °C |
| Media pulgada verde | 54 | −5,0 °C | −9,4 °C |
| Racimo apretado | 55 | −2,8 °C | −6,1 °C |
| Primer rosado | 57 | −2,2 °C | −4,4 °C |
| Botón rosado a caída de pétalos | 59 a 69 | −2,2 °C | −3,9 °C |
| Fruto recién cuajado | 71 | −1 a −2 °C (caen frutos) | falta |

Confianza **Alta**: INIA da los mismos −2,2 y −3,9 °C en plena flor, y el dato de fruto cuajado (F7).

| Condición | Efecto | Fuente | Confianza |
|---|---|---|---|
| Lluvia prolongada en floración | Menos polinización y cuaja; más sarna | F7, F11 | Alta |
| Menos de 5 °C tras la polinización | El polen puede no germinar | F12 | Alta |
| Menos de 18 °C | Las abejas de miel vuelan poco | F12 | Media |
| Más de 30 °C con aire seco (humedad bajo 40 %) | Golpe de sol en la fruta | F13 | Alta |
| Noches calurosas antes de cosecha | Menos color rojo | F7 | Media |

**Golpe de sol:** la piel expuesta supera los 40 °C y se quema aunque el aire esté cerca de 30 °C. F13
indica de 5 a 15 % de fruta dañada en Gala y de 25 a 40 % en las tardías (Braeburn, Fuji, Pink Lady). Una
**alerta de 30 °C desde noviembre hasta la cosecha** sería útil aquí.

## 6. Variedades y polinización

| Variedad | Código | Época | Alelos S | Nota |
|---|---|---|---|---|
| Gala (Royal, Brookfield, Galaval) | GAL | Temprana | S2S5 | La más plantada en Ñuble (F3) |
| Fuji | FUJ | Tardía | S1S9 | Tiende a alternar años; sensible a russet y golpe de sol |
| Cripps Pink (Pink Lady, Rosy Glow) | CRP | Tardía | S2S23 | La que más demora |
| Granny Smith | GRS | Tardía | S3S23 | Fruto verde |
| Red Delicious (Scarlet, Red Chief, Red King Oregon) | RED | Media | S9S28 | Mutaciones de la misma variedad |
| Braeburn | BRA | Tardía | S9S24 | — |
| Golden Delicious | GOL | Media | S2S3 | En parte se poliniza sola (F12) |
| Jonagold | JON | falta | S2S3S9 | **No sirve como polinizante** |
| Reineta (patrimonial) | REI | falta | falta | 152 g; 14,7 °Brix, en La Araucanía (F14) |
| Limona (patrimonial) | LIM | falta | falta | 83 g; 16,7 °Brix, en La Araucanía (F14) |

Los códigos son una propuesta. Los alelos vienen de la Universidad Estatal de Washington y de una lista sueca, que
**solo se pudieron leer en resumen** (F15): confianza Media. Las notas de Fuji salen de F4 y F13.

**Reglas para la app**

- Todas necesitan otra variedad cerca para dar fruta comercial (F12, confianza alta).
- **Dos mutaciones de la misma variedad no se polinizan:** Royal Gala no sirve para Brookfield (F12).
- Si comparten los dos alelos, no sirven. Si comparten uno, sirven **a medias**: Fuji con Red Delicious o
  Braeburn; Gala con Pink Lady o Golden. Sin alelos en común es lo mejor: Gala con Fuji o con Granny Smith.
- Las triploides, como Jonagold, no polinizan a ninguna (F12).
- Tienen que florecer a la vez. Fuji florece unos 10 días después que Gala (F7): el calce es parcial.
- También se usan manzanos ornamentales como polinizantes (F12).

## 7. Mediciones

| Medición | Unidad | Cómo se toma | Cuándo | Referencia | Fuente | Confianza |
|---|---|---|---|---|---|---|
| Diámetro del tronco | cm | 10 cm sobre la unión del injerto | Invierno | — | F5 | Alta |
| Yemas florales por árbol | n.º | Contar tras la poda | Receso | 1,2 por cada fruto final | F4 | Media |
| Frutos por árbol | n.º | Contar tras el raleo | 74, noviembre | Ver sección 8 | F5 | Alta |
| Carga | frutos por cm² de tronco | Frutos ÷ sección del tronco | Tras el raleo | 5 en Fuji | F5 | Media |
| Peso de fruto | g | Promedio de una muestra | Cosecha | más de 150 en Gala buena | F16 | Alta |
| Firmeza | libras | Presionómetro | Cada semana antes de cosecha | Sección 3 | F9 | Alta |
| Azúcar | °Brix | Refractómetro | Igual | Sección 3 | F9 | Alta |
| Almidón | 1 a 6 | Prueba de yodo | Igual | Sección 3 | F9 | Alta |
| Color rojo | % de la piel | A ojo o con foto | Igual | falta | — | — |
| Fruta con golpe de sol | % | Contar en una muestra | Desde diciembre | Sección 5 | F13 | Media |

**Cuidado con el almidón:** F9 usa escala de 1 a 6 y otros trabajos chilenos usan de 1 a 10 (F17). La app debe
guardar qué escala se usó.

## 8. Rendimiento

```text
sección del tronco (cm²) = 3,1416 × (diámetro ÷ 2)²
frutos objetivo          = carga objetivo (frutos por cm²) × sección del tronco
kg por árbol             = frutos por árbol × peso del fruto (g) ÷ 1000
t por hectárea           = kg por árbol × árboles por hectárea ÷ 1000
```

**Ejemplo (Fuji):** un tronco de 6 cm tiene 28 cm²; con 5 frutos por cm² son unos 141 frutos.

- **La cuaja de 80 % de la app no sirve aquí.** En manzano basta con que se fecunde del **2 al 8 %** de las flores
  (F12): usar 80 % inflaría el resultado al menos 10 veces. La estimación debe partir de **frutos contados
  después del raleo**.
- La carga objetivo es de Fuji. Para las demás variedades **falta**.
- En Ñuble, árboles de Fuji sin ralear llegaron a cerca de 16 frutos por cm², y con la mitad raleada, a 9 (F5).

| Dato | Valor | Fuente | Confianza |
|---|---|---|---|
| Gala, huertos comerciales reales, Curicó y Longaví | 68 a 87 t/ha | F4 | Alta |
| Buen huerto convencional: Fuji / Pink Lady / Gala / Red Delicious / Granny Smith | 70 / 90 / 60 / 70 / 80 t/ha | F16 | Media |
| Gala en M.9 por año, del 1 al 5 | 0, 18, 36, 54 y 68 t/ha | F16 | Media |
| Granny Smith y Golden en Cauquenes, sin alta densidad | 30 y 29 t/ha | F8 | Media |
| Manzano orgánico, meta | más de 50 t/ha | F6 | Media |
| Árboles por hectárea | 889 (4,5 × 2,5 m) a 2.193 (3,8 × 1,2 m) | F4 | Alta |

El huerto orientado a exportar descarta fruta: en los dos casos de F4 se embaló en categorías altas el 84 y el 70 %.
La app debería separar **cosechado** de **embalado**.

### Contar manzanas en una foto

Hay un ensayo chileno con teléfono, en Fuji (F5), que sirve de advertencia:

- **Una foto por árbol no alcanzó** para distinguir árboles con mucha y con poca carga: las hojas tapan frutos.
- Contar **por cuadrantes** de la foto funcionó mejor y se relacionó bien con el conteo real (R² 0,91), aunque no
  separó la carga media de la baja.
- Los frutos verdes se confunden con las hojas; con día nublado las fotos salen mejor.

**Propuesta:** contar a mano en 3 a 5 árboles y usar la foto solo para comparar entre árboles.

## 9. Plagas y enfermedades

**Ya tienen ficha en la app; basta asociarlas a manzano:** oídio (*Podosphaera*; en manzano es *P. leucotricha*,
F11), cabrito del frambueso, arañita roja o bimaculada, polilla *Proeulia*, chanchito blanco, pulgones,
*Phytophthora* y agalla del cuello (F18, F6).

**Ya pedidas para cerezo o avellano; una ficha sirve para todos:** polilla de la manzana, escama de San José,
polilla oriental, escolito, arañita roja europea, plateado, sierra, chicharra, chinche verde y chinche parda (F18, F19).

**Faltan solo por manzano:**

| Nombre | Nombre científico | Tipo | Cómo se reconoce | Época | Fuente |
|---|---|---|---|---|---|
| Sarna o venturia | *Venturia inaequalis* | Enfermedad, la principal | Manchas aterciopeladas verde oliva en hojas; costras y grietas en fruto | Fin de agosto a diciembre; más en septiembre y octubre | F11, F20, F21 |
| Cancro europeo | *Neonectria* (*Nectria*) *galligena* | Enfermedad, clave en el sur | Manchas café bajo las yemas; cancros hundidos con anillos; puntos rojos en el borde | Infecta en la caída de hojas, abril a mediados de mayo | F21 |
| Pulgón lanígero | *Eriosoma lanigerum* | Plaga cuarentenaria | Lana blanca en ramas y cuello; al aplastarlo sale rojo; agallas en raíces | Primavera a otoño; invierno en raíces | F22 |
| Arañita parda | *Bryobia rubrioculus* | Plaga | Hojas pálidas al inicio de la temporada | Septiembre a diciembre | F18 |

### Sarna: cuándo avisar

- Las esporas necesitan **hojas mojadas** y entre 6 y 26 °C, con óptimo de 15 a 20 °C (F21).
- Período crítico en Osorno: **de puntas verdes a caída de pétalos** (53 a 69), última semana de septiembre a fines
  de octubre (F21).
- Los síntomas aparecen a los 9 días con 17 a 24 °C y a los 17 días con 9 °C (F20).

**Alerta propuesta (supuesto):** entre 53 y 69, avisar si hay lluvia y la temperatura está entre 6 y 26 °C. La
cantidad de horas de hoja mojada que hacen falta **quedó sin fuente leída**.

### Polilla de la manzana: días grado

- Base **10 °C**, máximo 31 °C (F23). Una generación necesita unos **650 días grado** (F18): hasta tres generaciones en
  Angol y solo dos en Osorno.
- En La Araucanía vuela desde **octubre o noviembre** hasta abril. Las mayores capturas de 1990-91 fueron en
  diciembre, enero y marzo (F18).
- **Punto de partida:** la primera captura sostenida de machos en la trampa. Así se validó en Maule (F23). F19 usa una
  fecha fija, el 1 de agosto.

**No programar un umbral de capturas todavía. Las fuentes se contradicen mucho:**

| Fuente | Cuándo tratar |
|---|---|
| F19, Chile 2008 | 35 machos por trampa en una semana en primavera; 14 en diciembre; 3 a 4 en enero |
| F24, Washington | Más de 5 en total entre los 97 y los 236 días grado; en verano, más de 3 en 139 días grado |

La diferencia es de varias veces. La app puede guardar capturas y calcular días grado, sin decir cuándo aplicar.

### Arañitas: se suceden en la temporada

Primero la parda (máximo en octubre y noviembre), luego la roja europea (diciembre a febrero) y al final la
bimaculada (marzo y abril) (F18). Sirve para sugerir cuál buscar según la fecha.

**Problemas sin parásito**, útiles como ficha: golpe de sol, russet (piel áspera), bitter pit y añerismo.

## 10. Contradicciones, lo que falta y qué programar

**Contradicciones:** horas de frío y días grado a plena flor (sección 4), umbral de capturas y punto de partida de
la polilla (9), y la escala de almidón (7).

**Falta:** días grado de Gala, Fuji y Pink Lady; carga objetivo por variedad; fechas de La Araucanía al sur; horas de
hoja mojada para sarna; y una fuente de alelos leída completa.

**No se pudo abrir:** varias tesis chilenas de carga frutal en Gala, en un sitio que rechaza programas automáticos
(core.ac.uk), y la ficha de manzano de Ciren, que ya no está en su enlace. Si alguien consigue la tesis «Ultra Red
Gala/MM111, Maule», respondería la carga objetivo de Gala: su resumen habla de 54, 76 y 92 t/ha con carga baja, media
y alta.

**Para revisar en terreno:** anotar la fecha de plena flor y la de cosecha por variedad. Con dos temporadas se
corrigen los días de la sección 3 para cada zona.

**Para programar, por orden de respaldo**

1. Escala `manzano_bbch.csv`, hitos hasta 87 y hojas aparte de flor y fruto.
2. Cosecha estimada por días desde plena flor, con su tabla de madurez.
3. Alertas de helada por estado y de golpe de sol.
4. Fichas de sanidad y aviso de sarna.
5. Rendimiento desde frutos contados y diámetro del tronco.
6. Variedades y aviso de polinizante.
7. Días grado con base 10 °C, marcados como «referencia».

## 11. Fuentes

Consultadas el 2026-12-28.

| N.º | Autor, año y título | Enlace | ¿Se abrió? | Zona |
|---|---|---|---|---|
| F1 | Meier (ed.), 2001. Monografía BBCH; frutales de pepita, Meier et al., 1994 | [Monografía](https://www.masaf.gov.it/flex/AppData/WebLive/Agrometeo/MIEPFY800/BBCHengl2001.pdf) | Sí | General |
| F2 | Odepa, 2026. Boletín de fruta, marzo | [Odepa](https://www.odepa.gob.cl/publicaciones/boletines/boletin-de-fruta-marzo2026) | Sí | Chile |
| F3 | INIA, 2020. Frutales mayores en la Región de Ñuble (Libro 39) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/8fd78f6d-e695-4ad0-9618-dd8d7b847d07/content) | Sí, en parte | Ñuble |
| F4 | Carrasco, 2019. Manzanos: radiografía de huertos productivos | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/e60e0615-8428-44bd-81eb-177e0153e614/content) | Sí | Maule |
| F5 | Meza, 2023. Estimación de la carga frutal en manzano cv. Fuji a través de imágenes digitales (U. de Concepción) | [Tesis](https://repositorio.udec.cl/bitstreams/ef60f671-a905-4d4d-875e-555d7c6bc0f6/download) | Sí | Chillán, 12 árboles |
| F6 | Pino y Díaz, 2012. Manejo agronómico de manzanos orgánicos (Boletín 232) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/ab0794a5-6c87-42d9-94c1-3bddc6394528/content) | Sí, en parte | Maule y Biobío |
| F7 | Cruz. El clima y su efecto sobre la productividad y calidad del manzano (INIA Quilamapu) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/165b4d90-4695-4e3a-b95c-454fad42e943/content) | Sí | Llano central |
| F8 | INIA, 2001. Frutales para el secano interior: carozos y pomáceas (Boletín 30), cap. 10 | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/c7812b8f-2600-4a5c-b4b6-ecc9076c1ff6/content) | Sí | Cauquenes, Maule |
| F9 | El Mercurio, Campo, 2015. Buscando la cosecha perfecta (tabla del Centro de Pomáceas, U. de Talca) | [El Mercurio](https://www.elmercurio.com/Campo/Especiales/Manzanas2015/07_Precosechaycosecha.aspx) | Sí | Zona central |
| F10 | Penn State Extension. Orchard Frost: Critical Temperatures | [Penn State](https://extension.psu.edu/orchard-frost-critical-temperatures-for-various-fruits) | Sí | EE. UU. |
| F11 | Cruz, 2003. El oídio y la sarna del manzano (Tierra Adentro) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/2cba7554-1c6c-493f-883c-6d80bb7935b6/content) | Sí, en parte | Chile |
| F12 | Penn State Extension, 2026. Orchard Pollination | [Penn State](https://extension.psu.edu/orchard-pollination-pollinizers-pollinators-and-weather) | Sí | EE. UU. |
| F13 | Valenzuela, Muñoz y otros, 2011. Daño por sol y color rojo en manzano | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/a23d87ac-ac88-485e-b841-7f4520ef26e3/content) | Sí, en parte | Curicó |
| F14 | Gutiérrez-Gamboa y otros, 2025. Manzanos patrimoniales en el secano de Nahuelbuta (Informativo 226) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/10e130b2-7694-48d0-b417-3c07ebc42602/content) | Sí | La Araucanía |
| F15 | Washington State University, alelos S; lista sueca para Jonagold | [WSU](https://treefruit.wsu.edu/?p=16313) · [SLU](https://pub.epsilon.slu.se/id/document/13765) | **No**; solo resumen | EE. UU. y Suecia |
| F16 | Carrasco, 2014. Avances en los nuevos sistemas de producción de manzanas en Chile | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/2b145e3a-32b1-4fc5-bc22-f03d466a4b6b/content) | Sí | Chile |
| F17 | Torres y otros, 2018. El uso del DA-Meter para evaluar madurez | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/1f33a50f-8f22-47ef-8b0d-1e5a108e146c/content) | Sí, en parte | O'Higgins y Maule |
| F18 | Aguilera. Plagas del manzano en la IX Región de La Araucanía | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/6eb870d3-f3ae-4b33-93c4-0f28bdf3e836/content) | Sí, en parte | La Araucanía |
| F19 | Charlín, 2008. Técnicas de muestreo de las principales plagas de pomáceas (Aconex 97) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/230243cd-12c3-48ab-a968-11f739e826fe/content) | Sí | Chile |
| F20 | Grinbergs y France, 2018. Sarna del manzano: control químico y resistencia | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/07460eb9-6ebd-4f93-9c78-85bc51490beb/content) | Sí | Chile |
| F21 | Acuña, 1991. Principales enfermedades que afectan al manzano en la Décima Región | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/7ba8a0a8-92fb-42a1-8e55-538d5f7e0f5a/content) | Sí | Osorno |
| F22 | Devotto, 2017. Pulgón lanígero del manzano (Ficha INIA 05) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/ed30bc38-f6a6-4e1c-a246-91329c4d73dc/content) | Sí | Chile |
| F23 | Barros-Parada y otros, 2015. Modelación de la polilla de la manzana en Maule (ChileanJAR 75) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/f49f601a-e794-446c-95b3-3627fbe317d0/content) | Sí, en parte | Maule |
| F24 | Washington State University. Codling moth (se convirtió de °F a °C) | [WSU](https://treefruit.wsu.edu/crop-protection/opm/codling-moth/) | Sí | EE. UU. |
