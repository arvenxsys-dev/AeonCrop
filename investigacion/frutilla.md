# Ficha: frutilla (*Fragaria × ananassa*)

- **Estado:** en curso. Escala BBCH, variedades, rendimiento por planta, heladas, umbrales de plagas y sanidad se
  pueden programar. Días grado: no.
- **Última revisión:** 2026-12-28
- **Zona a la que aplica:** Chile central y centro-sur, sobre todo la costa de Maule; La Araucanía para fechas.
  Incluye una parte sobre la **frutilla blanca** (*Fragaria chiloensis*) de Nahuelbuta.
- **Resumen:** es el cultivo más distinto para el cuaderno. **Tiene botones, flores y frutos maduros a la vez durante
  meses** y se cosecha muchas veces, así que un solo estado y una sola fecha de cosecha no la describen. A cambio, es
  la ficha con más **umbrales de plagas** publicados en Chile.

Los números F1, F2… remiten a la sección 11. Confianza: **Alta**, **Media** o **Baja** (reglas en
[`PLANTILLA.md`](PLANTILLA.md)). «Supuesto» marca lo deducido aquí.

## 1. Identidad

| Campo | Valor | Fuente | Confianza |
|---|---|---|---|
| Clave | `frutilla` | app | — |
| Nombre científico | *Fragaria × ananassa* | F1 | Alta |
| Tipo | Planta baja perenne, que se renueva cada 1 a 3 años | F2, F3 | Alta |
| Superficie en Chile | **falta**; no se encontró una cifra reciente | — | — |
| Dónde se produce | Región Metropolitana y Maule: cerca de 80 % de la superficie | F2 | Media |
| Variedades más usadas en Maule | Monterey 45,8 % y Camarosa 35,4 % de los productores | F4 | Alta |
| Datos que la app debe pedir | Variedad, **fecha de plantación**, plantas por hectárea, año de la planta y si va **al aire libre, en túnel o en sustrato** | F2, F5 | Alta |

La **fecha de plantación** manda sobre casi todo: define cuándo parte la cosecha y cuánto se produce.

## 2. Escala BBCH

Escala completa, con nombres propios y los hitos marcados: **[`frutilla_bbch.csv`](frutilla_bbch.csv)**
(36 estados). Fuente: Meier et al. (1994), en la monografía BBCH (F1). Confianza alta.

- No usa los estadios 2 ni 3. Es la única ficha con el **4: estolones** y plantas hijas.
- La cosecha se reparte en tres códigos: **85** primeros frutos con color, **87** cosecha principal y **89** segunda
  cosecha.
- No tiene 891 a 899.

**Hitos para informes:** 11 primera hoja, 55 aparición de flores, 61 inicio de flor, 65 plena flor, 81 fruto blanco,
85 inicio de cosecha y 87 cosecha principal.

### Qué cambia en la app

- **Los estados 5 a 8 conviven en la misma planta**, sobre todo en variedades de día neutro. La floración es
  continua mientras otros frutos maduran (F5).
- La regla «sin retroceso» no sirve aquí: tras la cosecha principal vuelven a aparecer flores.
- **Propuesta:** en vez de un estado único, anotar en cada visita **cuántos botones, flores, frutos verdes y frutos
  maduros** hay por planta. El BBCH queda como dato general del cuartel: el estado más frecuente.
- La app ya cuenta esas estructuras en foto para frambuesa: es la que mejor se aprovecha en este cultivo.

## 3. Calendario esperado

### Según la fecha de plantación (F2, F6)

| Grupo | Plantación | Producción |
|---|---|---|
| Día corto (Camarosa, Benicia, Palomar) | Verano: 15 dic a 30 ene | Oct a dic (60 a 70 %, fruta más grande) y feb a abr (30 a 40 %) |
| Día corto | Otoño: mayo, solo en clima templado | Igual período |
| Día neutro (Albión, San Andreas, Monterey, Portola) | Primavera: 1 sep a mediados de oct | Dic a abr |
| Día neutro | Verano: ene a mediados de feb | Sep a abr |
| Día neutro | Otoño: mayo, solo en la costa templada | Sep a abr |

Confianza **Alta** como guía. F2 pone el fin de la plantación de primavera el 1 de octubre y F6, el 15.

### Fechas medidas

| Lugar | Dato | Fuente | Confianza |
|---|---|---|---|
| Chanco y Pelluhue, Maule, 2024-25, Albión | Cosecha de octubre a abril; **la mitad de la fruta ya estaba cosechada el 26 de diciembre** | F7 | Alta |
| La Araucanía, al aire libre | Cosecha del 4 de noviembre a fines de abril | F8 | Media |
| La Araucanía, con túnel | Hasta 30 días antes y hasta 25 días después | F8 | Media |
| Cauquenes, macrotúnel y sustrato, plantada el 1 de febrero | Primera cosecha a los 140 días (21 de junio) | F5 | Alta |

- **De flor abierta a fruto maduro pasan unas 4 a 5 semanas**, más si hace frío (extensiones de Manitoba y Cornell,
  solo resumen; F9 observó un mes en frutilla blanca). Confianza Media. Con las flores contadas hoy, la app podría
  anticipar la fruta de un mes más.
- Sacar las primeras flores atrasa la cosecha de 30 a 40 días, pero baja el total (F10). La app debería permitir
  anotar ese **raleo de flores**.

**La temporada:** conviene que parta el **1 de mayo** (supuesto): cae después de la última cosecha y antes de la
primera del sur. Un cuartel plantado en enero necesita además su propia fecha de plantación.

## 4. Días grado, frío y largo del día

**Días grado: falta. No programar.** Las fuentes usan bases distintas: 7 °C en el ensayo de Cauquenes (F5) y 0, 3, 5 o
7 °C según el proceso en estudios de otros países (solo resumen). F5 acumuló 1.476 días grado hasta la primera
cosecha, pero **sacando las flores** hasta el día 80: no sirve para una plantación normal.

| Condición | Valor | Fuente | Confianza |
|---|---|---|---|
| Frío antes de plantar | 380 a 700 horas entre 0 y 7 °C, según variedad | F2 | Alta |
| Día corto forma flores | Con días de 8 a 11 horas de luz y temperatura fresca | F2 | Alta |
| Día neutro emite flores | Con el **suelo sobre 12 °C**, sin importar el largo del día | F2 | Alta |
| Las raíces crecen mejor | Con el suelo sobre 12 °C | F2 | Alta |
| Aparecen estolones | Con 12 a 14 horas de luz | F2 | Alta |

La **temperatura del suelo** es aquí tan importante como la del aire: conviene poder registrarla.

## 5. Heladas, lluvia y calor

| Estado | BBCH (supuesto) | Temperatura crítica |
|---|---|---|
| Botón que asoma en la corona | 55 | −12,2 °C |
| Botón cerrado y apretado | 57 | −5,6 °C |
| Botón con pétalos a la vista | 58 y 59 | −3,3 °C |
| **Flor abierta** | 60 a 67 | **−1,1 °C** |
| Fruto verde | 71 a 73 | −2,2 °C |

Fuente: F11, de EE. UU., convertida de °F a °C. Confianza **Alta**. Ontario da los mismos valores, salvo −2,2 °C para
el botón con pétalos a la vista (solo resumen). Es la temperatura del tejido, uno o dos grados menor que la del aire.

- **Aviso propuesto (supuesto):** 1 °C con flores abiertas. Como hay flores durante meses, el aviso vale toda la
  primavera, no unos días.
- **Cómo se ve el daño:** el centro de la flor queda oscuro (F11). Sirve para una ficha con foto.

| Condición | Efecto | Fuente | Confianza |
|---|---|---|---|
| Más de 32 °C | Aborta flores y baja la floración | F2 | Alta |
| Follaje mojado y más de 15 °C | Botritis | F12 | Alta |
| Lluvia en cosecha | Fruta podrida | F2 | Alta |
| Viento | Conviene cortina o microtúnel | F8 | Media |

## 6. Variedades

| Variedad | Código | Tipo | Plantas/ha | Producción (g/planta) | Peso de fruto (g) | Nota |
|---|---|---|---|---|---|---|
| Monterey | MNT | Día neutro | 60.000 | 1.300 | 16 a 24 | Sensible a oídio |
| Camarosa | CMR | Día corto | 55.000 | 1.500 | falta | Sensible a oídio |
| Albión | ALB | Día neutro | 62.000 | 1.200 | 21 a 27 | Más azúcar (10 a 14 °Brix); resiste mejor el oídio |
| San Andreas | SAA | Día neutro | 62.000 | 1.300 | 22 a 25 | Fruto grande; buena para túnel |
| Portola | PRT | Día neutro | 64.000 | 1.800 | falta | La de mayor potencial; sensible a *Phytophthora* |
| Cristal | CRI | Día neutro | 50.000 | 1.600 | 13 a 16 | Resiste oídio |
| Cabrillo | CBR | Día neutro (supuesto) | falta | falta | 13 a 17 | — |
| Benicia | BEN | Día corto | 55.000 | 1.500 | falta | Resiste oídio y tolera lluvia |
| Palomar | PAL | Día corto | 67.000 | 1.500 | falta | Sensible a *Phytophthora* |
| Sabrina | SBR | Día corto | 60.000 | 1.200 | 24 a 28 | La más tardía en túnel |
| Fortuna | FOR | Día corto | 52.000 | falta | falta | — |

Tipo, densidad y producción: F2. Pesos: F5, en sustrato y macrotúnel; el rango es entre sustratos. Fortuna: F4. Los
códigos son una propuesta.

- **Las producciones son un potencial.** En ensayos reales de Cauquenes fueron menores (sección 8).
- En Maule la densidad real promedio es de 61.618 plantas/ha, pero va de 18.000 a 133.000 (F4): **no usar un valor
  fijo**, hay que pedirlo.
- No necesita polinizante, pero sí abejas: sin ellas los frutos salen deformes (F10).

### Frutilla blanca (*Fragaria chiloensis*)

Es otra especie, nativa y cultivada en Contulmo y Purén. Conviene manejarla como **cultivo o variedad aparte**:

| Dato | Valor | Fuente |
|---|---|---|
| Flor | Desde mediados de agosto; una sola cosecha importante | F3, F9 |
| Cosecha | Cerca de octubre en Nahuelbuta; dura 1 a 2 meses | F3, F9 |
| Peso de fruto | 6 a 14 g cultivada; 1 a 2 g silvestre | F3 |
| Vida de la plantación | Cerca de 10 años según productores; los 2 primeros casi sin fruta | F9 |
| Rendimiento | 0,6 t/ha con manejo tradicional y 4,1 t/ha con manejo de INIA | F13 |
| Punto de cosecha | Entre 2/3 y 3/4 del fruto **rosado pálido** | F9 |

**Cuidado con la escala:** 81 es «fruto blanco» y 85 «fruto con color». En frutilla blanca el fruto maduro **es casi
blanco**: la app podría dar por verde una fruta lista. Hay que cambiar el texto de esos estados.

## 7. Mediciones

| Medición | Unidad | Cómo se toma | Cuándo | Referencia | Fuente | Confianza |
|---|---|---|---|---|---|---|
| Botones, flores, frutos verdes y maduros | n.º por planta | Contar en 10 plantas (supuesto) | Cada visita | falta | — | — |
| Coronas por planta | n.º | Contar | Fin de invierno | 3 a 4 en blanca de 2.º año | F9 | Media |
| Hojas por planta | n.º | Contar | Mensual | — | F7 | Media |
| Estolones por planta | n.º | Contar y anotar si se cortaron | Primavera y verano | 12 a 47 en blanca | F3, F9 | Media |
| Fruta cosechada | g por planta | Pesar por metro de platabanda y dividir por sus plantas | **Cada cosecha** | 600 a 1.500 por temporada | F7 | Alta |
| Peso de fruto | g | Promedio de 15 frutos | Cada cosecha | Sección 6 | F5 | Media |
| Azúcar | °Brix | Refractómetro | Cada cosecha | 7 a 12 | F5, F7 | Alta |
| Fruta podrida o deforme | % | Contar en una muestra | Cada cosecha | falta | — | — |
| Plantas muertas | % | Contar por sector | Mensual | falta | — | — |

Las **plantas muertas** importan más que en un frutal: varias enfermedades de raíz avanzan por manchones.

## 8. Rendimiento

```text
t por hectárea = kg por planta × plantas vivas por hectárea ÷ 1000
fruta del próximo mes (kg) = (flores + frutos verdes) por planta × % que llega a cosecha × peso de fruto (g)
                             × plantas ÷ 1000
```

- La primera es la que se usa. La segunda es un **supuesto** para anticipar la fruta de 4 a 5 semanas.
- **% que llega a cosecha: falta** en frutilla comercial. En la blanca, 11 frutos de 15 flores (73 %) en plantas de
  segundo año, pero solo 2 de 6 en otro grupo (F9). El 80 % de la app no está respaldado, pero aquí no es absurdo.
- La cosecha se **suma pasada por pasada**. La app debe mostrar el acumulado, no una fecha de cosecha.

| Dato | Valor | Fuente | Confianza |
|---|---|---|---|
| Albión en suelo, costa de Maule, 2024-25 | 0,6 a 1,5 kg por planta | F7 | Alta |
| Albión, macrotúnel, 290 días | 0,90 a 0,97 kg por planta | F5 | Alta |
| San Andreas, macrotúnel, 290 días | 0,81 a 1,09 kg por planta | F5 | Alta |
| Monterey, macrotúnel, 290 días | hasta 0,89 kg por planta | F5 | Alta |
| Sabrina, macrotúnel, 290 días | 0,57 a 0,88 kg por planta | F5 | Alta |
| Empresas y medianos productores | más de 50 t/ha | F2 | Media |
| Frutilla agroecológica, valle central del Maule | 45 t/ha usadas en el análisis económico | F14 | Media |

**Ejemplo:** 0,9 kg por planta con 60.000 plantas vivas son 54 t/ha. Calza con las 50 t/ha de F2.

**Cuánto demora cada caja:** la cosecha es el mayor costo de mano de obra. En el análisis de F14, 27 de los 42 millones
de pesos por hectárea del primer ciclo fueron de cosecha.

## 9. Plagas y enfermedades

### Umbrales publicados por INIA (F15)

| Plaga | Cómo se revisa | Actuar cuando |
|---|---|---|
| Arañita bimaculada | 50 folíolos centrales con lupa de 10×, cada semana desde el trasplante hasta los 120 días | **5** por folíolo en otoño, **10** en verano, **20** en cosecha |
| Trips | Sacudir 100 flores por hectárea sobre fondo oscuro, cada 10 a 15 días | **10** por flor |
| Pulgones | 100 hojas por hectárea | Más de **30 %** de hojas con pulgones |
| Gusanos cortadores | 100 plantas por hectárea | Más de **10 %** de plantas chicas con daño en hojas |
| Burritos y gusanos blancos | 20 cubos de suelo de 20 × 20 × 30 cm por sector, antes de plantar | Al encontrar larvas |

- Confianza **Media**: están en un manual chileno, pero el de trips viene de otros países (F16) y F15 advierte que el de
  arañita cambia según el vigor y la variedad.
- **Si más de 30 % de los pulgones está parasitado, no aplicar** (F15).
- En Curanipe, un predio sin insecticidas mantuvo los trips estables y con enemigos naturales; en otro, con
  aplicaciones, subieron igual (F16).
- Son los primeros umbrales de estas fichas que la app **puede mostrar**: siempre como «conviene revisar», con su
  fuente y sin recomendar productos.

### Fichas

**Ya están en la app; basta asociarlas a frutilla:** burrito de la frutilla, gorgojo negro de la vid, cabrito del
frambueso, burrito de la vid y de bandas blancas, pololos y gusano blanco, pulgones, trips, arañita bimaculada (F15),
botritis, *Phytophthora*, verticilosis y oídio (F12). El oídio de la app es del mismo género (*Podosphaera*) que el de
frutilla.

**Faltan:**

| Nombre | Nombre científico | Tipo | Cómo se reconoce | Época | Fuente |
|---|---|---|---|---|---|
| Nemátodo de la frutilla | *Aphelenchoides fragariae* | Plaga reglamentada | Brotes torcidos, hojas chicas de aspecto vidrioso y sin dientes en el borde | Primeras hojas tras plantar; aumenta con lluvia | F17, F18 |
| Viruela | *Ramularia tulasnei* | Enfermedad | Manchas redondas de borde púrpura y centro café claro o gris | Con lluvia y 20 a 25 °C; peor en la costa y el sur | F12 |
| Corazón rojizo | *Phytophthora fragariae* | Enfermedad | Raíz con el centro rojo; hojas de abajo se secan desde el borde | Mediados de primavera a verano | F12 |
| Pudrición de la corona | *Phytophthora cactorum* | Enfermedad | Corona rojiza a café por dentro; la planta se seca pareja | Primavera y verano | F12 |
| Rizoctoniosis | *Rhizoctonia solani* | Enfermedad | Raíces negras; fruta chica que se seca | Sobre todo el 2.º año | F12 |
| Tizón de la hoja | *Phomopsis obscurans* | Enfermedad | falta | falta | F12 |
| Fusariosis | *Fusarium oxysporum* | Enfermedad ocasional | Marchitez de la planta | falta | F12 |
| Pulgón de la frutilla | *Chaetosiphon fragaefolii* | Plaga | Verde claro, bajo la hoja; **transmite virus** | Desde primavera | F15 |
| Gusanos cortadores | *Agrotis* spp. y otros | Plaga | Plantas nuevas cortadas; larva gris bajo el suelo | Tras plantar | F15 |
| Tijereta | *Forficula auricularia* | Plaga | Hoyos en la fruta; activa de noche | Desde mediados de septiembre | F15 |
| Chaqueta amarilla | *Vespula germanica* | Plaga y riesgo para cosecheros | Come fruta madura | Verano | F15 |

Las dos *Phytophthora* se distinguen **cortando la corona y la raíz**: es una buena ficha con fotos comparadas.

### Nemátodo de la frutilla: avisar al SAG

- Se detectó en Chile en 2022. Hoy el SAG lo trata como plaga **presente y reglamentada en material de propagación**, con
  medidas para viveros desde agosto de 2025 (F18).
- INIA pide **contactar al SAG** ante síntomas y no intentar un diagnóstico propio (F17).
- Se mueve con plantas contaminadas y con el agua sobre las hojas. **Para la app:** pedir el **vivero de origen** de las
  plantas es un dato muy valioso.

### Botritis y oídio: dos avisos opuestos

- **Botritis:** follaje mojado **y** más de 15 °C, con flores o frutos presentes (F12).
- **Oídio:** más de 20 °C y **sin necesidad de agua** sobre la hoja; la humedad del aire ayuda (F12).

La duración de hoja mojada necesaria para botritis **no se encontró**.

## 10. Contradicciones, lo que falta y qué programar

**Contradicciones:** fin de la plantación de primavera (sección 3), temperatura crítica del botón (5) y producción
potencial frente a la medida (6 y 8).

**Falta:** superficie nacional; días grado; porcentaje de flores que llega a cosecha; peso de fruto de Camarosa y
Portola; fechas del sur en años recientes; y síntomas de tizón de la hoja.

**Para revisar en terreno:** marcar 20 flores abiertas y anotar cuándo se cosecha cada fruto. En un mes se obtienen los
**días de flor a fruto y el porcentaje de cuaja** de tu variedad, los dos datos que más faltan.

**Para programar, por orden de respaldo**

1. Conteo de botones, flores y frutos por planta en cada visita, junto a la escala `frutilla_bbch.csv`.
2. Cosecha acumulada por pasadas, en kg y en gramos por planta.
3. Fecha de plantación, plantas vivas por hectárea y vivero de origen.
4. Alerta de helada con flores abiertas.
5. Umbrales de plagas y fichas de sanidad.
6. Frutilla blanca aparte, con sus textos de madurez.
7. Fruta esperada del próximo mes, marcada como «estimación».

## 11. Fuentes

Consultadas el 2026-12-28.

| N.º | Autor, año y título | Enlace | ¿Se abrió? | Zona |
|---|---|---|---|---|
| F1 | Meier (ed.), 2001. Monografía BBCH; frutilla, Meier et al., 1994 | [Monografía](https://www.masaf.gov.it/flex/AppData/WebLive/Agrometeo/MIEPFY800/BBCHengl2001.pdf) | Sí | General |
| F2 | Morales y Vargas (eds.), 2017. Manual de manejo agronómico de la frutilla (Boletín 382) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/d0d07e74-4f7f-4ce0-bb2f-6d588167b363/content) | Sí, en parte | Chile |
| F3 | Reyes, Tapia y Figueroa, 2018. Caracterización de frutilla blanca (Boletín 363, cap. 2) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/6f72b1a6-0b62-4c88-962a-8d176d8e189f/content) | Sí | Nahuelbuta y Maule |
| F4 | INIA, 2024. Línea base tecnológica de pequeños productores de berries del Maule (Boletín 507) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/070c8665-4140-4e68-bb14-5d802e3bfb02/content) | Sí, en parte | Maule |
| F5 | Balbontín y otros, 2020. Variedades de frutilla sobre distintos sustratos en macrotúnel (Informativo 70) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/0645aadd-4e3a-4eb6-92de-87291d33c081/content) | Sí | Cauquenes |
| F6 | INIA, 2013. Variedades de frutilla (Boletín 262, cap. 2) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/8358731a-28cf-4d99-b893-fd13e4f24795/content) | Sí | Chile |
| F7 | Sánchez, Morales y González, 2025. Frutilla cultivada en suelo (Informativo INIA Raihuén 82) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/b6443c4b-82e7-4dab-ada5-eb9962620df4/content) | Sí | Costa de Maule |
| F8 | González. Frutillas bajo túnel en La Araucanía | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/a4639895-1031-41af-96ae-0de050d5da4d/content) | Sí | La Araucanía |
| F9 | Maureira y Lavín, 2005. Frutilla de fruto blanco en el secano costero | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/f0eed73f-6983-4d40-8f6b-d2c723eb8446/content) | Sí | Costa de Maule |
| F10 | Balbontín y otros, 2020. Manejo calendarizado de frutillas en macrotúnel (Informativo 73) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/ad0dbc9e-d3bf-47af-bf1e-ed0206b86585/content) | Sí | Cauquenes |
| F11 | Penn State Extension, 2026. Frost and Freeze Damage on Berry Crops | [Penn State](https://extension.psu.edu/frost-and-freeze-damage-on-berry-crops) | Sí | EE. UU. |
| F12 | France, 2013. Manejo de enfermedades en frutilla (Boletín 262, cap. 6) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/17c4f012-4f1e-44ef-be39-6f8ae63c1670/content) | Sí | Chile |
| F13 | INIA, 2018. Análisis económico de frutilla blanca en Nahuelbuta (Boletín 363) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/e94f5116-bd35-4054-8bc7-a8642f7f5eee/content) | Sí, en parte | Nahuelbuta |
| F14 | González y Morales, 2021. Frutillas agroecológicas en Maule (Informativo INIA Raihuén 78) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/c66105eb-e0d0-48b0-8454-d46c6417c279/content) | Sí | Maule |
| F15 | Cisternas, 2013. Insectos y ácaros plaga en frutilla (Boletín 262, cap. 8) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/ae6dd352-fb31-48aa-b8bd-aa76865b2dbf/content) | Sí | Chile |
| F16 | Gerding y Rodríguez, 2012. Monitoreo y manejo de trips en frutilla (Boletín 252, cap. 11) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/98c982bb-3b6d-4ef8-99b9-94527a19e73d/content) | Sí | Costa de Maule |
| F17 | Meza y otros, 2023. Avances y desafíos en el manejo del nemátodo de la frutilla (Ficha INIA 234) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/f3d957be-2f6d-4ab8-9142-de6e3fc0527e/content) | Sí | Zona central |
| F18 | SAG. Nemátodo del enanismo de primavera de la frutilla | [SAG](https://www.sag.gob.cl/ambitos-de-accion/nematodo-del-enanismo-de-primavera-de-la-frutilla-aphelenchoides-fragariae) | Sí | Chile |
