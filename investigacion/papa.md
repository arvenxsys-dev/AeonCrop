# Ficha: papa (*Solanum tuberosum*)

- **Estado:** en curso. Escala BBCH, días grado, calendario, variedades, rendimiento y sanidad se pueden programar.
  Falta la temperatura exacta de daño por helada.
- **Última revisión:** 2026-12-28
- **Zona a la que aplica:** Chile, de Coquimbo a Los Lagos; lo más medido es La Araucanía y Osorno.
- **Resumen:** es el primer cultivo anual con ficha. **Todo se cuenta desde la fecha de plantación**, y la cosecha
  está bajo tierra: hay que sacar plantas para saber cómo va. Es la ficha con **mejores días grado chilenos**:
  INIA midió cada etapa en ocho variedades. Su mayor riesgo es el tizón tardío.

Los números F1, F2… remiten a la sección 11. Confianza: **Alta**, **Media** o **Baja** (reglas en
[`PLANTILLA.md`](PLANTILLA.md)). «Supuesto» marca lo deducido aquí.

**Tres palabras que se repiten:** el **tubérculo** es la papa. El **estolón** es el tallo subterráneo donde se forma.
La **tuberización** es el momento en que la punta del estolón empieza a engrosar.

## 1. Identidad

| Campo | Valor | Fuente | Confianza |
|---|---|---|---|
| Clave | `papa` | app | — |
| Nombre científico | *Solanum tuberosum* | F1 | Alta |
| Tipo | Hortaliza anual; se planta un tubérculo, no una semilla | F2 | Alta |
| Superficie en Chile | 38.553 ha en la temporada 2025-26 | F3 | Alta |
| Dónde se planta | La Araucanía 27 % y Los Lagos 20 % | F3 | Alta |
| Duración | 90 a 170 días, según variedad y zona | F2, F4 | Alta |
| Datos que la app debe pedir | **Fecha de plantación**, variedad, **destino** (temprana, guarda, semilla o industria), distancia, calibre de la semilla, riego y cultivo anterior | F2 | Supuesto |

El **cultivo anterior** importa: después de pradera hay más gusanos del suelo (F2).

## 2. Escala BBCH

Escala con nombres propios y los hitos marcados: **[`papa_bbch.csv`](papa_bbch.csv)** (66 estados). Fuente: Hack et
al. (1993), en la monografía BBCH (F1). Confianza alta. Se dejaron fuera los códigos intermedios 24 a 28, los de más
de 73 en bayas y la versión de tres dígitos.

- El **3 es la cobertura de la entre hilera**: 35 es la mitad de las plantas tocándose y 39, cerca de 90 %.
- El **4 es el tubérculo**, y es el que manda en la cosecha: 40 inicio, 48 tamaño máximo y 49 piel firme.
- Los estadios 7 y 8 son de la baya, el fruto verde de la planta. No sirven para la cosecha.
- El 99 es «producto cosechado».

**Hitos para informes:** 09 emergencia, 39 cobertura completa, 40 inicio de tuberización, 65 plena flor, 91 inicio de
hojas amarillas, 49 piel firme y 99 cosecha.

### Qué cambia en la app

- La planta puede estar a la vez en 39, 43 y 65. Conviene separar **planta y flor** de **tubérculo**; sirve la misma
  pieza que para avellano y nogal.
- El tubérculo solo se ve **sacando plantas**. La app debe pedirlo como muestreo, no en cada visita.
- La flor no es un hito seguro: algunas variedades, como Pehuenche-INIA, no florecen o botan la flor (F5).
- Un cuartel empieza y termina en meses, y puede tener otro cultivo después. Hace falta **fecha de inicio y de
  término por cultivo**, no solo por temporada.

## 3. Calendario esperado

### Duración de cada etapa desde la plantación (F4)

| Etapa | Osorno | Punta Arenas |
|---|---|---|
| Emergencia | 25 a 30 días | 40 a 45 |
| Inicio de tuberización | 50 a 60 | 70 a 85 |
| Floración | 55 a 70 | 90 a 105 |
| Cosecha | 150 a 170 | 150 a 170, sin llegar a madurar |

Confianza **Alta**. En la zona centro-norte la flor llega a los 70 a 80 días y el ciclo es de unos 120 (F2).

### Plantación y cosecha por zona (F2)

| Zona | Tipo | Plantación | Cosecha |
|---|---|---|---|
| Valparaíso | Temprana | Fin jul a ini ago | Nov a dic |
| Valparaíso | Primavera | Sep a oct | Feb a mar |
| Valparaíso | Cuaresmera | Ene a feb | May a jun |
| O'Higgins | Temprana | Jul | Dic |
| O'Higgins | Guarda | Sep | Abr |
| O'Higgins | Cuaresmera | Ene | May |
| Ñuble interior, con riego | Guarda | Oct | Desde mar |
| Arauco | Temprana | Mediados a fin ago | Dic |
| Arauco | Guarda | Sep a oct | Desde mar |
| La Araucanía, costa | Temprana | Jul a ago (Isla Huapi, desde junio, F6) | Nov a dic |
| La Araucanía | Mediana estación, 70 % de la producción | Fin ago a 1.ª quincena oct | Desde ene |
| La Araucanía | Tardía | Mediados oct a dic | Desde abr |
| Los Ríos | Guarda | Fin sep a nov | Desde mar |
| Los Lagos | Temprana, costa y lagos | Desde jul a ago | Desde dic |
| Los Lagos | Guarda | Fin sep a fin nov | Mar a may |

Confianza **Alta** como guía. En Osorno la mejor fecha fue de **fines de septiembre a la primera semana de octubre**;
antes hay heladas y después, sequía (F7, ensayos de 1980 y 1986).

**La temporada de papa es la del cultivo:** parte el día de plantación. Hay cuarteles plantados en junio y otros en
enero, así que ninguna fecha fija de inicio sirve para todos.

## 4. Días grado

**Base 4 °C, contados desde la plantación.** Promedio de tres temporadas en INIA Remehue, Osorno (F4).

| Variedad | Emergencia | Inicio de tuberización | Floración | Madurez |
|---|---|---|---|---|
| Patagonia-INIA | 250 | 500 | 600 | 1.410 |
| Puyehue-INIA | 220 | 510 | 640 | 1.400 |
| Karú-INIA | 260 | 500 | 670 | 1.400 |
| Desirée | 250 | 500 | 650 | 1.390 |
| Pukará-INIA | 220 | 480 | 550 | 1.300 |
| Yagana-INIA | 250 | 480 | 600 | 1.290 |
| Rayún-INIA | 260 | 510 | 600 | 1.460 |
| Kuyén-INIA | 250 | 500 | 690 | 1.520 |

- Leídos de un gráfico de barras, con error de unos ±10. El texto confirma 1.300 a 1.500 a madurez, con promedio
  1.400. Confianza **Alta** para Osorno y **Media** para otras zonas.
- Ejemplo de la fuente: plantada el 1 de noviembre de 2017, llegó a madurez el 12 de marzo en Osorno (134 días) y el
  9 de mayo en Chiloé (190 días).
- **La tuberización es casi igual en todas** (480 a 510): es el dato más firme para un aviso.
- El desarrollo es más rápido entre 17,5 y 24 °C, y se frena por encima (F4). En la zona central, en verano, la suma
  simple puede adelantarse.
- **La app usa base 5 °C desde el 1 de septiembre.** Aquí debe ser base 4 °C desde la plantación.

No aplica el frío invernal. El tubérculo semilla sí tiene un reposo de 4 a 5 meses antes de brotar (F8).

## 5. Heladas, agua y temperatura

| Condición | Efecto | Fuente | Confianza |
|---|---|---|---|
| Helada con la planta brotada | Quema el follaje; las repetidas pueden matarla | F9 | Alta |
| Helada con papas cerca de la superficie | La pulpa se pone gris o café y se deshace | F10 | Alta |
| Falta de agua en tuberización | Menos papas por planta | F11 | Alta |
| Falta de agua en llenado | Papas más chicas y ciclo más corto | F11 | Alta |
| Papas expuestas a la luz | Se ponen verdes; no sirven para consumo | F2 | Alta |
| Suelo bajo 8 °C en cosecha | Se golpean y dañan más; conviene sobre 10 °C | F2 | Alta |
| Suelo muy húmedo o con lluvia en cosecha | Evitar cosechar | F2 | Alta |

**Temperatura exacta de daño: falta.** Ninguna fuente abierta la da. Un resumen habla de −2 a −3 °C,
sin aclarar la especie de papa (F12, no leído). **Propuesta:** avisar en **1 °C** desde `09`, que es la temperatura a la que
INIA enciende el riego contra heladas (F9).

**Agua:** en La Araucanía el cultivo usó 370 a 390 mm por temporada (F5). En plantaciones de secano, una temporada
seca bajó el rendimiento a la mitad (F13).

## 6. Variedades

### Variedades de INIA (F8)

| Variedad | Código | Piel | Días a cosecha | Papas por planta | t/ha en ensayo | Tizón tardío | Virus Y | Nematodo dorado |
|---|---|---|---|---|---|---|---|---|
| Patagonia-INIA | PAT | Roja | 140 a 150 | 9 a 10 | 78 | MR | S | falta |
| Porvenir | POR | Roja | 130 a 140 | 15 a 16 | 91 | MS | S | S |
| Puyehue-INIA | PUY | Roja | 140 | 11 a 14 | 74 | MS | S | MR |
| Yaike | YAI | Amarilla | 130 a 140 | 15 a 17 | 75 | MS | Resistencia extrema | S |
| Rayún-INIA | RAY | Amarilla | 150 | 10 a 17 | 79 | R | falta | R |
| Kuyén-INIA | KUY | Amarilla | 135 a 140 | 11 a 12 | 65 | MS | S | falta |
| Suyai | SUY | Morada | 140 | 9 a 10 | 85 | R | S | R |
| Aspel | ASP | Morado azul | 130 | 23 a 24 | 67 | R | S | falta |
| Quelhue | QUE | Roja, pulpa roja | 150 | 20 a 21 | 67 | R | S | R |

R resistente, MR medianamente resistente, MS medianamente susceptible, S susceptible. Rendimiento promedio de 5 años
**con riego y en ensayo, en Osorno**: no usarlo como meta de un predio. El código es una propuesta. Confianza Alta.

### Otras muy usadas (F2, F6)

| Variedad | Código | Dato |
|---|---|---|
| Desirée | DES | Roja, semitardía, de reposo medio; no es la mejor para temprano |
| Karú-INIA | KAR | De las más usadas para temprano en la costa |
| Pukará-INIA | PUK | Reposo corto; temprana |
| Pehuenche-INIA | PEH | Rústica, tuberiza rápido, tolera tizón; preferida en la costa de Saavedra |
| Cardinal | CAR | Reposo corto, brota antes que Desirée; resistente a nematodo dorado (F14) |
| Asterix | AST | Muy usada con riego y en agricultura empresarial |
| Cornado, Rodeo, Rosara, Yagana-INIA | COR, ROD, ROS, YAG | Presentes en varias zonas |

El catálogo de INIA llama «Yaike», «Porvenir» y otras sin el apellido «INIA». Atlantic y Shepody son muy
susceptibles a tizón: en un ensayo sin fungicida perdieron más de 90 % del follaje, contra 45 % en Patagonia (F15).

**No hay polinizantes:** se cosecha el tubérculo, no el fruto.

## 7. Mediciones

| Medición | Unidad | Cómo se toma | Cuándo | Referencia | Fuente | Confianza |
|---|---|---|---|---|---|---|
| Emergencia | % | Plantas nacidas ÷ tubérculos plantados en un tramo | 25 a 45 días | falta | — | — |
| Tallos principales por planta | n.º | Contar los que salen del tubérculo madre | Tras la emergencia | Desirée 3,7 a 4,7; Yagana 4,4 a 5,7 | F16 | Alta |
| Tallos por hectárea | n.º | Plantas por ha × tallos por planta | Igual | 140.000 a 200.000 para consumo; 200.000 a 300.000 para semilla | F16 | Alta |
| Cobertura de la entre hilera | % | A ojo o con foto desde arriba | Hasta `39` | 90 % es completa | F1 | Alta |
| Papas por planta | n.º | Sacar plantas y contar | Desde `40` | 9 a 24 según variedad | F8 | Alta |
| Peso por calibre | kg | Menos de 35, 35 a 45, 45 a 55, 55 a 65 y más de 65 mm | Muestreo y cosecha | Sección 8 | F6 | Alta |
| Piel firme | sí o no | Frotar con el pulgar: no se despega | Antes de cosechar | 95 % de las papas | F1 | Alta |
| Tizón tardío | % de follaje | Abrir las plantas y mirar hojas de abajo | Cada semana desde la emergencia (supuesto) | Sección 9 | F2 | Alta |

**La cobertura es lo que mejor puede medir la app con una foto** desde arriba: verde sobre suelo, sin contar nada
escondido (supuesto).

## 8. Rendimiento

```text
kg por planta   = papas por planta × peso medio de la papa (g) ÷ 1000
t por hectárea  = kg por planta × plantas por hectárea ÷ 1000
plantas por ha  = 10.000 ÷ (distancia entre hileras × distancia sobre hilera)
```

La forma más segura es **sacar un tramo conocido**: por ejemplo 3 m de hilera en varios puntos, pesar todo y pasar a
hectárea (supuesto). La cuaja de 80 % de la app **no se debe usar aquí**.

Ejemplo de escala: a 0,8 × 0,3 m (F7) hay unas 41.700 plantas por hectárea. Con 1 kg por planta salen 41,7 t/ha.

### Rendimientos de referencia

| Situación | t/ha | Fuente | Confianza |
|---|---|---|---|
| Promedio nacional, encuesta 2025-26 | 33,9 | F3 | Alta |
| Promedio del sur, cinco temporadas hasta 2022 | Cerca de 28 | F5 | Media |
| La Araucanía, temprana de secano | 15 a 25 | F2 | Alta |
| La Araucanía, mediana estación, secano | 25 a 30 | F2 | Alta |
| La Araucanía, mediana estación, riego | 40 a 50 | F2 | Alta |
| Ñuble interior, con riego | 35 a 40 | F2 | Alta |
| Los Ríos, guarda | 35 a 50 | F2 | Alta |
| Predios familiares de la costa, temprana, 2020 a 2023 | 26 a 44, unas 30 en promedio | F6 | Alta |
| Ensayo en Tranapuente, 2017 a 2020 | Patagonia 47,0; Puyehue 46,2; Karú 42,9; Desirée 41,0 | F6 | Alta |

La encuesta oficial cambió de método y advierte que no se compara con los años anteriores (F3).

**Semilla:** en Desirée, de 1,2 t/ha con tubérculos de 28 a 35 mm a 5,2 t/ha con los de 55 a 65 mm (F16).

**Estructuras en la foto:** planta, cobertura, flor y papas ya cosechadas sobre el suelo. Las papas bajo tierra no se
pueden contar por foto.

## 9. Plagas y enfermedades

**Ya tienen ficha en la app; basta asociarlas a papa:** pulgones, trips, arañita, burrito de bandas blancas
(*Naupactus leucoloma*), gusano blanco (*Hylamorpha elegans*), pudrición gris y virosis (F2). Gusanos cortadores ya
se pidió para frutilla.

**Faltan:**

| Nombre | Nombre científico | Tipo | Cómo se reconoce | Época | Fuente |
|---|---|---|---|---|---|
| **Tizón tardío** | *Phytophthora infestans* | Enfermedad, la principal | Manchas acuosas verde oscuro en el borde de hojas de abajo; **pelusa blanca por debajo**; avanza en días | Todo el cultivo, con humedad | F2, F15 |
| Tizón temprano | *Alternaria solani* | Enfermedad | Manchas café con **anillos**, en hojas viejas; sin pelusa blanca | Fin de temporada, con calor | F2 |
| Costra negra | *Rhizoctonia solani* | Enfermedad | Costras negras en la piel; cancros en tallos; papas aéreas | Plantación fría y temprana | F17 |
| Sarna común | *Streptomyces* spp. | Enfermedad de la piel | Descripción: falta | falta | F17 |
| Pudrición blanda, pie negro | *Pectobacterium* spp. | Enfermedad | Descripción: falta | Exceso de agua, bodega | F17 |
| Polilla de la papa | *Phthorimaea operculella* | Plaga | Galerías en hojas y papas; larva hasta 1,5 cm con mancha rosada | Primavera y verano; poca en el sur | F18, F19 |
| Pilme | *Epicauta pilme* | Plaga | Escarabajo negro de 9 a 14 mm, muslos anaranjados; deja solo la nervadura | Fines de oct y verano | F2 |
| Gusano alambre | *Conoderus*, *Grammophorus*, *Medonia* | Plaga del suelo | Larva dura y cilíndrica, hasta 1,4 cm; galerías en la papa | Tras pradera, suelo seco | F2 |
| Langostino | *Empoasca curveola* | Plaga | Verde, 3 mm, en cuña; hojas enrolladas como quemadas | Mediados de ene a fin feb; hasta Biobío | F2 |

### Plagas y enfermedades cuarentenarias: avisar al SAG

| Nombre | Nombre científico | Señal | Fuente |
|---|---|---|---|
| Carbón de la papa | *Thecaphora solani* | Tumores en la base del tallo o en la papa, con puntos negros por dentro. **La planta se ve sana** | F2, F20 |
| Marchitez bacteriana | *Ralstonia solanacearum* | Planta marchita de golpe; mucosidad blanca al cortar el tallo o en los «ojos» | F2, F20 |
| Nematodo dorado | *Globodera rostochiensis* | Manchones de plantas débiles; bolitas blancas o amarillas en las raíces en floración | F2, F20 |
| Nematodo de la pudrición seca | *Ditylenchus destructor* | Manchas blancas bajo la piel, que se secan en bodega | F2 |

- Ante cualquiera de estas señales, la app debe decir: **no mover papas, tierra ni maquinaria, y contactar al SAG**.
  Nunca dar el diagnóstico por hecho.
- Se transmiten por la semilla y la tierra pegada. Conviene anotar **de dónde viene la semilla** y si es certificada.
- La semilla corriente tiene reglas desde julio de 2025 y solo se produce dentro del área libre de estas plagas (F21).
- La lista de comunas afectadas cambia: no guardarla fija en la app.

### Umbrales publicados en Chile

| Plaga | Cómo se revisa | Cuándo preocuparse | Fuente | Confianza |
|---|---|---|---|---|
| Polilla de la papa | Trampas con feromona: 2 en menos de 5 ha y 4 en más; dos veces por semana, y 50 plantas por ha | Más de **250 machos por trampa al día** | F18 | Media |
| Pulgones | 50 hojas de 50 plantas, cada semana, y trampas amarillas | **10 por trampa a la semana**, sobre todo en semilleros | F2 | Media |
| Langostino | Mirar debajo de hojas del medio | Ninfas en más de **10 %** de las hojas | F2 | Media |
| Gusano alambre | 6 a 12 cebos por cada 5 ha, a 15 a 30 cm de hondo | Más de **2 cebos** con larvas | F2 | Media |

- El propio manual aclara que en Chile no hay umbrales establecidos para pulgones ni langostino: son una guía.
- **El pilme casi nunca justifica un tratamiento.** La planta se recupera si el ataque es antes de la flor (F2).
- Polilla: base 11 °C y 367 días grado por generación (F19).

### Alerta de tizón tardío: se puede calcular

INIA validó en La Araucanía y Los Lagos, entre 2003 y 2006, el modelo **Blitecast** (F15). Usa temperatura, humedad y
lluvia por hora, desde la emergencia (50 % de las plantas).

**Día favorable:** en los últimos 5 días la temperatura media estuvo entre 7,2 y 25,5 °C, y en los últimos 10 días
llovió más de 30 mm.

**Puntos de severidad del día**, según las horas seguidas de humedad de 90 % o más:

| Temperatura media en esas horas | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| 7,2 a 11,6 °C | 15 h | 16 a 18 | 19 a 21 | 22 a 23 | 24 o más |
| 11,7 a 15,0 °C | 12 h | 13 a 15 | 16 a 18 | 19 a 21 | 22 o más |
| 15,1 a 26,6 °C | 9 h | 10 a 12 | 13 a 15 | 16 a 18 | 19 o más |

**Primera alerta:** 10 días favorables **o** 18 puntos acumulados. Los síntomas pueden aparecer 7 a 14 días después.

- **Contradicción en la misma fuente:** el texto dice humedad de 80 % y el cuadro, 90 %. Se propone 90 %, que es la
  cifra del cuadro y de su título.
- Después de la primera alerta la fuente pasa a decidir aplicaciones. **La app debe quedarse en «condiciones
  favorables: revise hojas de abajo»**, sin indicar productos ni frecuencia.
- INIA ya tiene su propia alerta y una [plataforma de enfermedades](https://enfermedadespapa.inia.cl): conviene
  enlazarla en vez de reemplazarla.

## 10. Contradicciones, lo que falta y qué programar

**Contradicciones:** humedad de Blitecast (sección 9), rendimiento promedio nacional según la encuesta (8), y tizón,
que según la fuente se desarrolla entre 7 y 25 °C para esporular (F2) o de 15 a 27 °C para avanzar (F15). Las dos
cifras miden cosas distintas.

**Falta:** temperatura de daño por helada, emergencia normal, descripción de sarna común y pudrición blanda, días
grado fuera de Osorno, y las papas por planta de Desirée, Karú, Pukará, Pehuenche y Asterix.

**Para revisar en terreno:** anotar plantación, emergencia y piel firme en dos temporadas ajusta los días grado al
lugar. Y sacar 5 plantas a los 60, 90 y 120 días muestra cómo crece la papa bajo tierra.

**Para programar, por orden de respaldo**

1. Fecha de plantación por cuartel y `papa_bbch.csv`, con planta y tubérculo por separado.
2. Días grado base 4 °C desde la plantación, con aviso de tuberización y de madurez.
3. Aviso de tizón tardío y su ficha.
4. Avisos «contactar al SAG» y origen de la semilla.
5. Rendimiento por muestreo y por calibre.
6. Demás fichas y umbrales, como «conviene revisar».

No programar todavía: temperatura de daño por helada como dato (solo el aviso en 1 °C) ni conteo de papas por foto.

## 11. Fuentes

Consultadas el 2026-12-28.

| N.º | Autor, año y título | Enlace | ¿Se abrió? | Zona |
|---|---|---|---|---|
| F1 | Meier (editor), 2001. Monografía BBCH; papa de Hack et al., 1993 | [PDF](https://www.masaf.gov.it/flex/AppData/WebLive/Agrometeo/MIEPFY800/BBCHengl2001.pdf) | Sí | General |
| F2 | INIA e INDAP, 2017. Manual del cultivo de la papa en Chile (Boletín 375; la portada dice N.º 10) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/eb442e66-2a05-4006-a9ea-0864969ef3d3/content) | Sí, en parte | Coquimbo a Los Lagos |
| F3 | Odepa, 2026. Boletín de la papa, octubre, y encuesta ENA de cosecha | [Odepa](https://www.odepa.gob.cl/publicaciones/boletines/boletin-de-la-papa-octubre-2026), [ENA](https://www.odepa.gob.cl/publicaciones/noticias/agro-en-la-prensa/ena-cosecha-cultivo-de-trigo-blanco-alcanzo-una-produccion-de-138-millones-de-quintales-metricos-en-el-periodo-2025-2026) | Sí | Chile |
| F4 | Sandaña y Martínez, 2019. Morfología y fisiología de la planta (Boletín 396, cap. 2) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/78d50167-a37d-4f5b-913e-d14b9bada1e6/content) | Sí | Osorno y Magallanes |
| F5 | López-Olivari y otros, 2022. Requerimientos hídricos de la papa consumo | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/14073ff0-3b9d-4571-a35b-7da1174d4150/content) | Sí | La Araucanía |
| F6 | Inostroza, 2023. Variedades para papa temprana, Araucanía Costera (Informativo 192) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/b7786b38-54aa-49c5-a761-ee67d9cba55d/content) | Sí | La Araucanía, costa |
| F7 | Sierra y otros. Épocas de plantación de papa en la Décima Región (Boletín Técnico 145) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/1d3047c0-f7af-4303-834c-922383a9140b/content) | Sí | Osorno |
| F8 | INIA, 2026. Catálogo de variedades de papa, temporada 2025-26 | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/f57194c6-7eeb-420c-9d05-7566a698fe3e/content) | Sí | Sur |
| F9 | Ojeda, Barría y Martínez, 2022. Control de heladas por aspersión en papa (Informativo 118) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/90e1a55f-6998-4bc7-be2c-3511cd620efb/content) | Sí | Magallanes |
| F10 | Universidad de California, UC IPM. Frost on Potatoes | [UC](https://ipm.ucanr.edu/PMG/GARDEN/VEGES/ENVIRON/potatofrost.html) | Sí | California |
| F11 | Pino, 2016. Efectos del estrés hídrico y de altas temperaturas en papa (Boletín 331) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/34cb0808-5479-499a-9702-47b00af2f5ea/content) | Sí, en parte | Chile |
| F12 | *HortScience* 27(3), p. 244. Daño por congelación en papa | [Artículo](https://journals.ashs.org/downloadpdf/view/journals/hortsci/27/3/article-p244.pdf) | **No**; solo resumen de búsqueda | General |
| F13 | Inostroza y otros, 2022. Papa y variabilidad climática en el secano costero | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/c3547229-15ed-431a-a3aa-a9b55f21b036/content) | Sí | La Araucanía, costa |
| F14 | SAG, 1995. Nematodos quistes de la papa (Folleto 14) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/5bbfdc0b-5d72-42be-8f1d-f61628a4b705/content) | Sí | Chile |
| F15 | Acuña y otros, 2019. Tizón tardío: manejo integrado con alerta temprana (Boletín 399) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/f8ea4428-57b6-4bf9-922a-e399688688aa/content) | Sí, en parte | La Araucanía a Los Lagos |
| F16 | Méndez, 2009. Plantación de papa y efecto de tallos en la producción (Boletín 193) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/b5127475-75d8-4798-a4d4-01b85568065f/content) | Sí | Sur |
| F17 | Méndez y Chahin, 2017. Enfermedades de la piel en papa | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/7f8cb88b-2737-4f71-b585-6d66b96c9680/content) | Sí | La Araucanía |
| F18 | INIA Intihuasi, 2016. Polilla de la papa (Ficha 1) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/59502761-5c6d-4c73-ad01-b45e83741907/content) | Sí | Norte y centro |
| F19 | INIA La Platina, 2008. Manejo integrado de la polilla de la papa (Tierra Adentro 80) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/a9fb7c2a-c1af-42b1-90d5-21b5946671cf/content) | Sí | Metropolitana y Coquimbo |
| F20 | SAG Los Lagos, 2013. Plagas cuarentenarias de la papa | [SAG](https://www.sag.gob.cl/sites/default/files/o.-plagas_cuarentenarias_papa.pdf) | Sí, en parte | Chile |
| F21 | SAG, 2025. Resolución 5.038: semilla corriente de papa | [SAG](https://www.sag.gob.cl/sites/default/files/Publicaci%C3%B3n%20Diario%20Oficial%205038.2025%20semilla%20corriente%20de%20papa.pdf) | Sí, en parte | Chile |
