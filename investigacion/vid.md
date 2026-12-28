# Ficha: vid (*Vitis vinifera*)

- **Estado:** en curso. Escala BBCH, días grado, calendario, heladas y sanidad se pueden programar. Falta el peso
  de racimo de la mayoría de las variedades.
- **Última revisión:** 2026-12-28
- **Zona a la que aplica:** Chile central y centro-sur, sobre todo Maule, Ñuble y Biobío; La Araucanía al sur para
  heladas, sanidad y variedades tempranas. Sirve para **uva de vino y de mesa**.
- **Resumen:** tiene los mejores días grado de todas las fichas: 24 variedades medidas en Chile, con una segunda
  zona que los confirma en parte. Dos cosas la distinguen: la unidad de trabajo es el **racimo**, y hay una plaga,
  *Lobesia botrana*, con **reglas obligatorias del SAG**.

Los números F1, F2… remiten a la sección 11. Confianza: **Alta**, **Media** o **Baja** (reglas en
[`PLANTILLA.md`](PLANTILLA.md)). «Supuesto» marca lo deducido aquí.

## 1. Identidad

| Campo | Valor | Fuente | Confianza |
|---|---|---|---|
| Clave | `vid` | app | — |
| Nombre científico | *Vitis vinifera* | F1 | Alta |
| Tipo | Frutal trepador caduco | F1 | Alta |
| Superficie de uva para vino | 116.962 ha en 2024 (84.768 tintas y 32.194 blancas); 7.474 ha menos que en 2023 | F2 | Alta |
| Superficie de uva de mesa | 31.326 ha en 2025; eran 45.489 ha en 2020 | F3 | Alta |
| Variedades de vino principales | Cabernet Sauvignon, Sauvignon Blanc, País y Carmenère: 56 % entre las cuatro | F2 | Alta |
| Dónde da la fruta | Brotes del año que nacen de yemas de sarmientos | F4 | Alta |
| Datos que la app debe pedir | **Uso** (vino o mesa), variedad, sistema de conducción, tipo de poda y riego o secano | F4, F5 | Alta |

Hay una cifra de 110.768 ha de uva para vino en 2025, pero solo en una nota de prensa vista en resumen.

## 2. Escala BBCH

Escala completa, con nombres propios y los hitos marcados: **[`vid_bbch.csv`](vid_bbch.csv)** (43 estados).
Fuente: Lorenz et al. (1994), en la monografía BBCH (F1). Confianza alta.

- No usa los estadios 2, 3 ni 4, y **no tiene 87 ni 891 a 899**.
- **89 es «listo para cosecha».** En manzano y cerezo es 87: el hito de cosecha tiene que definirse por cultivo.
- La **pinta** es 81. Es la palabra que se usa en Chile y conviene que la app la muestre.
- Las hojas (11 a 19) y los racimos (53 a 57) aparecen a la vez en el mismo brote.

**Hitos para informes y pronóstico:** 05 yema algodonosa, 08 brotación, 53 racimo visible, 65 plena flor, 71 cuaja,
81 pinta y 89 cosecha.

**Otra escala en uso.** INIA y la Universidad de Talca anotan con la de **Eichhorn y Lorenz**, modificada por
Coombe, que va de 1 a 47 (F6, F7). Equivalencias para quien ya registra con ella (supuesto, comparando textos):

| Estado | Eichhorn-Lorenz | BBCH |
|---|---|---|
| Yema hinchada | 2 | 01 a 03 |
| Yema algodonosa | 3 | 05 |
| Punta verde | 4 | 07 |
| Primera hoja separada | 7 | 11 |
| Racimo visible, 5 hojas separadas | 12 | 53 |
| Primera flor | 19 | 60 |
| Plena flor | 23 | 65 |
| Cuaja | 27 | 71 |
| Baya tamaño arveja | 31 | 75 |
| Racimo empieza a cerrarse | 32 | 77 |
| Pinta | 35 | 81 |
| Madurez de cosecha | 38 | 89 |

No mezclar los números: un 23 de una escala no existe en la otra.

## 3. Calendario esperado

Santiago (La Platina), temporada 1983-84 (F8). Fecha en que la mitad de las plantas estaba en cada estado:

| Variedad | Uso | Punta verde | Plena flor | Cuaja | Pinta | Madurez |
|---|---|---|---|---|---|---|
| Pinot Noir | Vino | 4 oct | 11 nov | 19 nov | 22 ene | 10 feb |
| Chardonnay | Vino | 3 oct | 10 nov | 17 nov | 17 ene | 17 feb |
| Sauvignon Blanc | Vino | 8 oct | 19 nov | 29 nov | 19 ene | 20 feb |
| Gewürztraminer | Vino | 1 oct | 15 nov | 25 nov | 17 ene | 20 feb |
| Riesling | Vino | 4 oct | 18 nov | 29 nov | 24 ene | 13 mar |
| Cabernet Sauvignon | Vino | 11 oct | 19 nov | 1 dic | 24 ene | 3 abr |
| Flame Seedless | Mesa | 1 oct | 19 nov | 28 nov | 31 dic | 23 ene |
| Thompson Seedless | Mesa | 19 sep | 19 nov | 25 nov | 17 ene | 8 feb |

- Madurez = 22 °Brix en vino y 18 °Brix en mesa.
- La cuaja de Thompson figura como «25.12» en la fuente, pero sus propios días acumulados dan 25 de noviembre: es
  un error de imprenta, corregido aquí.
- Confianza **Media**: es una sola temporada, antigua y de una zona más cálida que el sur.

**Otros lugares**

| Lugar y año | Dato | Fuente | Confianza |
|---|---|---|---|
| Talca, 1998-99 | Brotación: Chardonnay 10 sep, Cabernet 20 sep. Cosecha: Chardonnay 19 feb, Cabernet 26 mar | F7 | Media |
| Cauquenes, 2011 a 2016, País | Brotación entre la 2.ª quincena de sep y la 1.ª semana de nov; cosecha hacia la 1.ª semana de abr | F5 | Alta |
| Cauquenes, 2011 a 2016, Moscatel de Alejandría | Cosecha de fines de mar a la 1.ª quincena de abr | F5 | Alta |
| Cauquenes, 1977-78, País | De flor a pinta, 85 días; a madurez, 110 días | F23 | Media |
| Casablanca, 1998 a 2001, Sauvignon Blanc | 247 días de yema hinchada a madurez (23 °Brix) | F9 | Media |

**Orden de brotación** (F10): Chardonnay primero; Pinot Noir y Merlot 3 días después; Riesling 6; Sauvignon Blanc y
Syrah 8; Carignan 10 y Cabernet Sauvignon 14. En zonas con heladas, el orden importa más que la fecha.

**La temporada no debe partir el 1 de abril:** País, Moscatel y Cabernet se cosechan justo entonces. Conviene partir
el **1 de junio** (supuesto), igual que en manzano.

**Falta:** fechas de Biobío, La Araucanía y más al sur.

## 4. Días grado y frío

### Días grado, base 10 °C

Desde **yema hinchada**, La Platina (F8):

| Variedad | Punta verde | Plena flor | Cuaja | Pinta | Madurez |
|---|---|---|---|---|---|
| Pinot Noir | 70 | 262 | 305 | 918 | 1.095 |
| Chardonnay | 62 | 259 | 292 | 868 | 1.152 |
| Sauvignon Blanc | 92 | 301 | 397 | 887 | 1.177 |
| Gewürztraminer | 50 | 286 | 361 | 868 | 1.182 |
| Riesling | 70 | 299 | 401 | 941 | 1.349 |
| Cabernet Sauvignon | 103 | 304 | 418 | 940 | 1.486 |
| Flame Seedless | 50 | 305 | 391 | 697 | 929 |
| Thompson Seedless | 36 | 306 | 361 | 868 | 1.077 |

La fuente trae 16 variedades más. Sus autores piden cautela porque es un solo año.

**Comparación con otras zonas:**

| Variedad | La Platina | Otra zona | Fuente |
|---|---|---|---|
| Cabernet Sauvignon, a madurez | 1.486 | 1.558 en Talca | F7 |
| Chardonnay, a madurez | 1.152 | 1.275 en Talca | F7 |
| Sauvignon Blanc, a madurez | 1.177 | 1.082 en Casablanca | F9 |
| Moscatel de Alejandría, a madurez | 1.239 | **1.600 a 1.800 en Cauquenes** | F5 |
| Moscatel de Alejandría, a pinta | 995 | 1.248 en Cauquenes | F5 |
| País, a pinta | sin dato | 1.200 en Cauquenes | F5 |

- Confianza **Media**. Las tres primeras difieren entre 5 y 11 %, lo que es útil. **Moscatel no calza:** usar el dato
  de Cauquenes en el secano.
- Talca cuenta desde brotación y no desde yema hinchada; la diferencia es pequeña, porque en ese lapso casi no se
  suman días grado.
- **Cambios que esto pide en la app:** base **10 °C**, no 5 °C, y contar desde la yema hinchada (01) del cuartel.

### Pronóstico de azúcar

La Universidad de Talca publicó dos curvas de °Brix desde la pinta, según los días grado desde brotación (F7):

```text
Cabernet Sauvignon: °Brix = 23,5 − 703,65 × exp(−0,00417 × días grado)
Chardonnay:         °Brix = 25,5 − 1935,401 × exp(−0,00513 × días grado)
```

Con ellas, Cabernet llega a 22 °Brix cerca de los 1.475 días grado y Chardonnay cerca de los 1.230 (calculado aquí).
Confianza **Media**: ajustan muy bien (error menor a 1 °Brix), pero son de un predio y una temporada. Solo valen
**desde la pinta**; antes dan números sin sentido.

### Qué variedad madura en cada lugar

En Cauquenes se acumulan de 1.000 a 1.800 días grado por temporada, según el año (F6). Para el sur, INIA
recomienda variedades de ciclo corto: **Pinot Noir, Chardonnay, Sauvignon Blanc y Riesling** (F11). La app podría
comparar los días grado de un predio con lo que pide cada variedad: es útil antes de plantar.

**Frío:** 600 a 800 horas bajo 7 °C; de Temuco al sur se cumple casi siempre (F11). Confianza Media.

## 5. Heladas, lluvia y calor

| Estado | BBCH (supuesto) | Muere 10 % | Muere 50 % | Muere 90 % |
|---|---|---|---|---|
| Yema hinchada | 01 a 03 | −10,5 °C | −13,9 °C | −19,4 °C |
| Yema algodonosa | 05 | −3,3 °C | −6,1 °C | −12,2 °C |
| Brotación | 08 | −2,2 °C | −3,9 °C | −8,9 °C |
| Primera hoja | 11 | −1,9 °C | −2,8 °C | −6,1 °C |
| Segunda hoja | 12 | −1,7 °C | −2,2 °C | −5,5 °C |
| Tercera hoja | 13 | ver nota | falta | −3,3 °C |
| Cuarta hoja | 14 | ver nota | falta | −2,8 °C |

Fuente: F10, que adapta una tabla de la Universidad Estatal de Iowa. Confianza **Media**.

- **Nota:** para tercera y cuarta hoja la tabla imprime −2,2 °C en «10 %», más frío que para la segunda hoja. No
  tiene lógica: probablemente es el valor de 50 % corrido de columna.
- **Aviso propuesto (supuesto):** 0 °C desde 05 en adelante.
- Las heladas de septiembre y octubre van en aumento: en Cauquenes hubo **32 entre 2010 y 2018**, contra 2 en
  toda la década anterior (F10).
- Si muere la yema principal, brota la secundaria con menos fruta. Chardonnay recuperó un 32 % de la producción;
  Cabernet Sauvignon y Pinot Noir pierden menos (F10).

| Condición | Efecto | Fuente | Confianza |
|---|---|---|---|
| Lluvia en floración | Mala cuaja, racimos ralos | F4 | Alta |
| 10 mm o más en 24 h con más de 10 °C | Inicio de mildiú | F12 | Alta |
| Humedad de 90 % o agua libre por 15 h, cerca de 18 °C | Botritis | F12 | Alta |
| Más de 35 °C de golpe | Golpe de sol, pérdida de acidez | F13 | Media |

El golpe de sol ya es un problema en el sur: en **Angol**, Moscatel sin malla tuvo racimos de la mitad del peso que
bajo malla (F13).

## 6. Variedades

| Variedad | Código | Uso | Ciclo | Días grado a madurez | Nota |
|---|---|---|---|---|---|
| Cabernet Sauvignon | CAB | Vino tinto | Tardío | 1.486 a 1.558 | La más plantada; brota tarde, escapa mejor de heladas |
| País | PAI | Vino tinto | Tardío | falta | Rústica; todas sus yemas dan racimo (F4) |
| Carmenère | CRM | Vino tinto | falta | falta | — |
| Merlot | MER | Vino tinto | falta | falta | Brota temprano |
| Syrah | SYR | Vino tinto | falta | falta | Fertilidad de yemas dispareja (F4) |
| Pinot Noir | PIN | Vino tinto | Temprano | 1.095 | Apta para el sur |
| Carignan | CGN | Vino tinto | falta | falta | Tradicional del secano |
| Cinsault | CIN | Vino tinto | falta | falta | Tradicional del secano |
| Sauvignon Blanc | SAB | Vino blanco | Temprano | 1.082 a 1.177 | Apta para el sur |
| Chardonnay | CHA | Vino blanco | Temprano | 1.152 a 1.275 | Brota primero: más riesgo de helada |
| Riesling | RIE | Vino blanco | Medio | 1.349 | Apta para el sur |
| Moscatel de Alejandría (Italia) | MOS | Vino, mesa, pasas | Tardío | 1.600 a 1.800 | Muy sensible a oídio; sufre mala cuaja |
| Thompson Seedless | THO | Mesa | Temprano | 1.077 | Sin semilla |
| Flame Seedless | FLA | Mesa | Muy temprano | 929 | Sin semilla |

Los códigos son una propuesta. **No necesitan polinizante:** la app no debe mostrar ese aviso en vid (supuesto; no
se buscó fuente específica).

**Sinónimos frecuentes en el secano:** Moscatel de Alejandría se conoce como «Italia» (F5).

## 7. Mediciones

| Medición | Unidad | Cómo se toma | Cuándo | Referencia | Fuente | Confianza |
|---|---|---|---|---|---|---|
| Fertilidad de yemas | % por posición | Cortar yemas 1 a 10 del sarmiento y ver si traen racimo | Receso, antes de podar | País 100; Merlot más de 90; Cabernet más de 70 desde la 3.ª | F4 | Media |
| Yemas dejadas por planta | n.º | Contar tras la poda | Receso | falta | — | — |
| Brotes por planta | n.º | Contar | 12 a 53 | falta | — | — |
| Racimos por planta | n.º | Contar | 53 y de nuevo en 75 | 8 a 18 en País | F14 | Alta |
| Peso de racimo | g | Promedio de una muestra | 77 y cosecha | Sección 8 | F14 | Media |
| Azúcar | °Brix | Refractómetro, 40 bayas al azar por cuartel | Cada semana desde 81 | 22 a 24 en vino; 18 en mesa | F7, F8 | Alta |
| Acidez total | g/L de ácido sulfúrico | Laboratorio | Cada semana desde 81 | 4 a 5 a cosecha | F7 | Media |
| pH | — | pHmetro | Igual | 3,3 a cosecha | F7 | Media |
| Racimos con botritis u oídio | % | Contar en una muestra | 71 a 89 | falta | — | — |

El análisis de fertilidad dice qué poda conviene: si las yemas de la base no traen racimo, una poda corta deja la
planta sin producción (F4).

## 8. Rendimiento

```text
kg por planta  = racimos por planta × peso del racimo (g) ÷ 1000
t por hectárea = kg por planta × plantas por hectárea ÷ 1000
```

- **La cuaja de 80 % de la app no se usa aquí.** Se cuentan racimos, y su peso ya refleja cuántas bayas cuajaron.
- La planta es la unidad. En parrones y espalderas conviene descontar las **plantas faltantes**.
- El error típico al estimar es de **15 a 40 %** (F15, solo resumen): mostrar un rango, no un número exacto.

**País en secano interior, tres niveles de manejo, 5.210 plantas/ha (F14):**

| | Bajo | Medio | Alto |
|---|---|---|---|
| Racimos por planta | 8 | 13 | 18 |
| Peso de racimo (g) | 168 | 243 | 346 |
| kg por planta | 1,3 | 3,2 | 6,2 |
| kg/ha | 6.826 | 16.884 | 32.464 |

La fórmula calza con estos datos (1,3; 3,2 y 6,2 kg por planta).

| Otro dato | Valor | Fuente | Confianza |
|---|---|---|---|
| Cabernet Sauvignon, Talca, 1999 | 7,5 t/ha | F7 | Media |
| Chardonnay, Talca, 1999 | 8,5 t/ha | F7 | Media |
| Viñedos tradicionales del secano | menos de 4 a 5 t/ha | F14 | Media |
| Racimo de Cabernet / Carmenère / Syrah, Portezuelo y Ninhue, **plantas de 2 años** | 71 / 61 / 128 g | F14 | Baja |
| Racimo de Moscatel de Alejandría, Angol | 187 g al sol; 329 a 374 g bajo malla | F13 | Media |

**Más kilos no es mejor en uva de vino:** en País, pasar de 6,8 a 32 t/ha bajó el alcohol del vino de 14,9 a 11,9 %
(F14). El informe debería mostrar los kilos junto con el °Brix.

**Falta:** peso de racimo en plantas adultas de casi todas las variedades de vino, y de las uvas de mesa. Los pesos de
plantas de 2 años sirven solo como piso.

**Estructuras en la foto:** racimo en flor, racimo verde, racimo en pinta y racimo maduro. La app hoy cuenta
unidades sueltas: aquí tiene que contar **racimos, no bayas**. Las hojas tapan parte.

## 9. Plagas y enfermedades

### *Lobesia botrana*: tiene reglas del SAG

La polilla del racimo es **plaga cuarentenaria bajo control oficial**. También afecta a **arándano** y ciruelo (F16).

- Presente de Atacama a La Araucanía; tres generaciones al año (F16). Ñuble, Biobío y La Araucanía están en la
  estrategia de **supresión y erradicación** (F17).
- **Se declara un brote en vid con 2 adultos** capturados en trampas en un radio de 1.000 m, en 1 o 2 ciclos. El área de
  control es de 500 m (F17).
- El índice oficial es **capturas por trampa y día** = capturas ÷ (trampas × días). En las regiones de contención, 0,2 o
  más obliga a aplicar insecticida, incluso con confusión sexual (F17).
- El SAG publica las fechas de aplicación por zona de alerta (F17).

**Para la app:** registrar trampas y calcular ese índice sirve mucho. **No debe decir cuándo aplicar:** eso lo define
el SAG y cambia cada temporada. Ante una sospecha, mostrar «avisa al SAG». Las reglas citadas son de 2026-2027 y hay
que revisarlas cada año.

**Días grado:** F18 da un umbral cercano a 8 °C, y el SAG usa un modelo con base 9 °C (solo resumen). No usar la
base 10 °C de la planta ni programar el pronóstico todavía.

### Fichas

**Ya están en la app; basta asociarlas a vid:** burrito de la vid, gorgojo negro de la vid, chanchito blanco, polilla
*Proeulia*, trips, botritis, agalla del cuello y verticilosis (F12, F19, F20). La agalla en vid la
causa otra especie, *Agrobacterium vitis* (F12).

**Faltan:**

| Nombre | Nombre científico | Tipo | Cómo se reconoce | Época | Fuente |
|---|---|---|---|---|---|
| Polilla del racimo | *Lobesia botrana* | Plaga bajo control oficial | Flores unidas con seda («nidos»); bayas perforadas y podridas | Septiembre a otoño | F16, F18 |
| Oídio de la vid | *Uncinula necator* (*Erysiphe necator*) | Enfermedad, la principal | Polvo blanco grisáceo en hojas, brotes y bayas; bayas partidas o con cicatriz | Brotación a pinta | F21 |
| Mildiú | *Plasmopara viticola* | Enfermedad | Manchas aceitosas en hojas y pelusa blanca por debajo; racimos pardos | Primavera lluviosa | F12 |
| Pudrición ácida | Levaduras y bacterias | Enfermedad | Bayas que chorrean, con olor a vinagre | Madurez | F12 |
| Excoriosis | *Phomopsis viticola* | Enfermedad | Lesiones oscuras en la base de brotes y sarmientos | Primavera | F12 |
| Eutipiosis | *Eutypa lata* | Enfermedad de la madera | Brotes cortos y débiles; brazos que mueren | Primavera | F12 |
| Falsa arañita de la vid | *Brevipalpus chilensis* | Plaga cuarentenaria | Brotes débiles y hojas oscurecidas | Desde brotación | F20 |
| Erinosis | *Colomerus vitis* | Ácaro | Ampollas en la hoja con pelusa por debajo | Desde brotación | F4, F19 |
| Margarodes | *Margarodes vitis* | Plaga de raíz | Quistes redondos en raíces; plantas que decaen por manchones | Todo el año | F19 |

La ficha de **oídio de la app es de otra especie** (*Podosphaera*): no asociarla a vid. *Lobesia* ya se había pedido
para arándano: una ficha sirve para los dos. Los síntomas de mildiú, excoriosis, eutipiosis, falsa arañita y erinosis
son descripciones generales y conviene revisarlos con fotos antes de publicarlos.

### Oídio: cuándo avisar

- Período de riesgo: desde **brotes de 5 a 15 cm hasta la pinta** (8 a 12 °Brix) (F21, F22).
- Se desarrolla sobre 10 °C y poco sobre 30 °C, con óptimo para germinar de 25 °C (F22).
- **No necesita lluvia; mojar la hoja lo frena** (F22). Es al revés que mildiú y botritis: una alerta de «lluvia =
  enfermedad» sería falsa aquí.

**Alerta propuesta (supuesto):** entre 12 y 81, avisar tras varios días con temperaturas de 20 a 30 °C.

### Margarodes y burrito

- Margarodes: cinco quistes por muestra de suelo de 25 × 25 × 25 cm se considera daño económico (F19). Confianza
  Media: una sola fuente.

## 10. Contradicciones, lo que falta y qué programar

**Contradicciones:** días grado de Moscatel (sección 4), tabla de heladas en tercera y cuarta hoja (5) y base para
*Lobesia* (9).

**Falta:** peso de racimo por variedad; fechas y días grado de Carmenère, Merlot, Syrah, Carignan y Cinsault;
fechas de Biobío al sur; yemas por planta; y umbrales de oídio.

**No se pudo leer:** tesis de rendimiento de la U. de Talca, en un sitio que rechaza programas automáticos.

**Para revisar en terreno:** pesar 30 racimos por variedad en la cosecha daría el dato que falta. Anotar yema
hinchada, plena flor, pinta y cosecha permite comprobar los días grado de la sección 4 en tu zona.

**Para programar, por orden de respaldo**

1. Escala `vid_bbch.csv`, con cosecha en 89 y la palabra «pinta».
2. Días grado con base 10 °C desde yema hinchada, y fecha estimada de pinta y cosecha.
3. Alerta de helada desde yema algodonosa.
4. Fichas de sanidad, con *Lobesia* primero.
5. Registro de trampas e índice de capturas.
6. Rendimiento por racimos, con rango de error.
7. Curvas de °Brix para Cabernet y Chardonnay, como «referencia».

## 11. Fuentes

Consultadas el 2026-12-28.

| N.º | Autor, año y título | Enlace | ¿Se abrió? | Zona |
|---|---|---|---|---|
| F1 | Meier (ed.), 2001. Monografía BBCH; vid, Lorenz et al., 1994 | [Monografía](https://www.masaf.gov.it/flex/AppData/WebLive/Agrometeo/MIEPFY800/BBCHengl2001.pdf) | Sí | General |
| F2 | SAG, 2025. Informe ejecutivo, Catastro vitícola 2024 | [SAG](https://www.sag.gob.cl/sites/default/files/Informe%20ejecutivo%20Catastro%202024%20v2.0.pdf) | Sí | Chile |
| F3 | Odepa, 2026. Boletín de fruta, marzo | [Odepa](https://www.odepa.gob.cl/publicaciones/boletines/boletin-de-fruta-marzo2026) | Sí | Chile |
| F4 | Díaz y otros, 2020. Análisis de fertilidad de las yemas (Informativo INIA Raihuén 69) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/8a05492a-787b-4190-8aa0-73552f07bac1/content) | Sí | Maule |
| F5 | INIA, 2020. Uvas cultivadas en secano: País y Moscatel (Boletín 418, cap. 4) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/dd26fe31-a9fa-4dc7-a0f2-82abb25d6e3e/content) | Sí | Cauquenes e Itata |
| F6 | Reyes y Arribillaga, 2019. Grados día y fenología en vides (Boletín 415, cap. 8) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/87686d59-8fd5-4267-a554-75486ed515c3/content) | Sí | Cauquenes |
| F7 | Ortega-Farías y otros, 2002. Modelos predictivos de fenología y madurez, Cabernet Sauvignon y Chardonnay | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/cf62253b-ac53-4a13-9606-5431f65a080c/content) | Sí | Talca |
| F8 | Villaseca, Novoa y Muñoz, 1986. Fenología y sumas de temperaturas en 24 variedades de vid | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/73091858-538c-4af5-915b-79e1a40342cd/content) | Sí | Santiago |
| F9 | Villaseca, 2006. Condiciones de clima para la vid Sauvignon Blanc | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/49cd1a65-7f9f-44b1-bd12-b44033017d19/content) | Sí | Casablanca |
| F10 | Reyes y Salazar-Parra, 2020. Heladas en vides (Boletín 417, cap. 4) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/2874c0e0-6d90-40ac-82cd-e7df328cd4ef/content) | Sí | Cauquenes; tabla de EE. UU. |
| F11 | Mejías, 2019. Establecimiento de viñedos en el sur de Chile (Informativo INIA Remehue 202) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/81f66b87-3fa1-44c9-86a1-a97604e1efdf/content) | Sí | Temuco al sur |
| F12 | Cruz, 2004. Enfermedades de la vid en el secano interior (Boletín 111) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/efd49901-487b-4f6f-85be-414293966ce3/content) | Sí, en parte | Maule a Biobío |
| F13 | Gutiérrez-Gamboa y Crouchett-Rojas, 2025. Mallas y estrés térmico en vides del sur (Informativo 225) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/094cb8e4-f61f-4e64-bbcc-e7cde870a5f4/content) | Sí | Angol |
| F14 | INIA, 2004. Vid en el secano interior (Boletín 120, p. 51-79) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/8d2cf534-0048-4997-887c-7d5181571a43/content) | Sí, en parte | Secano de Maule y Biobío |
| F15 | Universidad de Talca. Estimación de rendimiento en viñedos | [Tesis](https://core.ac.uk/download/46750891.pdf) | **No**; solo resumen | Maule |
| F16 | Estay y otros, 2016. La polilla del racimo de la vid (Ficha INIA 18) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/243d6fef-e8a0-43c4-a392-5ed2e9000204/content) | Sí | Chile |
| F17 | SAG, 2026. Estrategia Programa Nacional *Lobesia botrana*, temporada 2026-2027 | [SAG](https://www.sag.gob.cl/sites/default/files/Estrategia%20PNLb.%20Temporada%202026-2027%2007082026.pdf) | Sí, en parte | Chile |
| F18 | Vitta, 2020. Antecedentes biológicos de *Lobesia botrana* (Boletín 419, cap. 1) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/4ff40604-3072-4044-a759-4114931ce56f/content) | Sí | Chile |
| F19 | Charlín, 2006-2007. Técnicas de muestreo de las principales plagas de la vid (Aconex) | [Parte A](https://biblioteca.inia.cl/server/api/core/bitstreams/48a97723-de82-499c-afc6-ef0f39708fca/content) · [Parte B](https://biblioteca.inia.cl/server/api/core/bitstreams/65871c80-26f1-400e-8082-21812f368236/content) | Sí, en parte | Chile |
| F20 | Red Agrícola. Actualidad de las plagas de importancia en uva de mesa | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/65f03d24-3eb7-4bfb-b069-d7e0aa3c28ba/content) | Sí, en parte | Chile |
| F21 | Sepúlveda, 2017. Uva oídio (Ficha INIA 14) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/acdcb7f9-d503-42ef-a855-75e23ce55abc/content) | Sí | O'Higgins |
| F22 | Campbell y otros. Pronóstico y efecto del ambiente en el oídio de la vid (Aconex 81) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/2e6eb024-b342-4a2b-87b6-79759de52f42/content) | Sí, en parte | Chile |
| F23 | Lavín, 1985. Fenología del desarrollo del fruto de vid cv. País en Cauquenes | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/eece70f9-6ba3-45bc-b750-2c0516bccada/content) | Sí | Cauquenes |
