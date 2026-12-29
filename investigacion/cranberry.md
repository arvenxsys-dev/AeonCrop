# Ficha: cranberry (*Vaccinium macrocarpon*)

- **Estado:** en curso. Heladas por estado, días grado, rendimiento por m², cuaja y peso del fruto se pueden
  programar. Faltan datos publicados de Chile: fechas, plagas y rendimiento por variedad.
- **Última revisión:** 2026-12-29
- **Zona a la que aplica:** La Araucanía y Los Ríos. Casi todo lo medido viene de Massachusetts, Maine, Wisconsin y
  Oregón.
- **Resumen:** el cranberry ya funciona en la app, pero usa varios valores que no le corresponden. Los tres más
  importantes: la **cuaja** es de 30 a 50 %, no de 80 %; el **fruto** pesa más de 1,2 g en la mayoría de las
  variedades; y el rendimiento se calcula **por m²**, porque no hay plantas separadas que contar.

Los números F1, F2… remiten a la sección 11. Confianza: **Alta**, **Media** o **Baja** (reglas en
[`PLANTILLA.md`](PLANTILLA.md)). «Supuesto» marca lo deducido aquí. Las fuentes de Estados Unidos usan otras unidades y
el hemisferio norte: aquí ya están convertidas, y las fechas corridas seis meses.

**Palabras que se repiten:** el **brote vertical** (*upright*) sale hacia arriba desde las guías y es el que da fruto.
La **cama** es el terreno plano donde se planta. **Cabeza de alfiler** (*pinhead*) es el fruto recién cuajado.

## 1. Identidad

| Campo | Valor | Fuente | Confianza |
|---|---|---|---|
| Clave | `cranberry` | app | — |
| Nombre científico | *Vaccinium macrocarpon* | F1 | Alta |
| Tipo | Arbusto rastrero siempreverde; cubre la cama con guías | F1, app | Alta |
| Superficie en Chile | 818 ha: 135 en La Araucanía y 683 en Los Ríos (2022) | F2 | Alta |
| Suelo | Capa de arena de unos 17 cm sobre la cama; necesita buen drenaje | F3 | Media |
| Cosecha | Inundando la cama por poco tiempo | F3 | Media |
| Datos que la app debe pedir | Variedad, año de plantación, superficie de la cama y si se cosecha con agua | F3, F4 | Supuesto |

En 2012 había 685 ha, con 83 en Los Lagos (F5). El resumen de 2022 ya no muestra cranberry en Los Lagos (F2).

## 2. Escala BBCH

**No se encontró una escala BBCH oficial para cranberry.** La app adaptó la suya de la de arándano y de «Villata y Ribera
(2019)», una fuente que no se pudo ubicar. Lo que sí hay es una guía con fotos de la Universidad de Massachusetts para los
estados de primavera (F6), y con ella se revisó la app.

La propuesta está en **[`cranberry_bbch.csv`](cranberry_bbch.csv)** (25 estados: los 24 de la app y uno nuevo). La columna
`cambio` dice qué hacer con cada uno. Confianza media: los nombres tienen respaldo, los códigos son una adaptación.

| Código | Hoy en la app | Qué cambia | Por qué |
|---|---|---|---|
| 07 | Yema blanca, «hinchamiento y elongación» | Corregir texto: la yema solo se aclara, aún no crece | F6 |
| 08 | No existe | **Agregar:** yema hinchada, con las escamas separándose | F6: su límite de helada es distinto |
| 09 | Repollo | Agregar tamaño: yema redonda de unos 2 mm | F6 |
| 51 | Cuello rugoso, «botón erguido» | Agregar tamaño: más de 1,3 cm de crecimiento nuevo | F1 |
| 93 | Aborto | Sacar de la sugerencia automática | Es un conteo de frutos, no el estado de la cama |
| 99 | Pedúnculo sin nada | Sacar de la sugerencia automática; no cambiar el código | Igual. En otros cultivos 99 es «cosechado» |

**El hito de fruta madura no funciona.** La app usa 89-1, que en cranberry no existe. Propuesta: usar **81** para inicio de
color, **85** para más de la mitad roja y **89** para cosecha.

**Hitos para informes:** 00 latencia, 09 repollo, 55 gancho, 61 primera flor, 65 plena flor, 71 cabeza de alfiler, 81
inicio de color y 89 cosecha.

### Qué cambia en la app

| Qué | Por qué |
|---|---|
| Anotar el porcentaje de cada estado, no solo uno | En la misma cama hay botones, flores y frutos a la vez |
| No mezclar brotes con flor y sin flor | Solo cerca de un tercio de los brotes da flor (F4, F7) |

## 3. Calendario

### Lo que la app usa hoy

La semana 1 parte el 7 de septiembre. Pasado a fechas, el calendario actual de la app es este:

| Estado | Fecha en la app | Qué dicen las fuentes | Confianza |
|---|---|---|---|
| 11 apertura de yema | 12 de octubre | Falta | — |
| 51 cuello rugoso | 9 de noviembre | Falta | — |
| 55 gancho | 23 de noviembre | Falta | — |
| 61 primera flor | 14 de diciembre | Falta | — |
| 65 plena flor | 28 de diciembre | Massachusetts: la cuaja ocurre a comienzos de enero (corrido seis meses) | Media: calza |
| 71 cabeza de alfiler | 25 de enero | Massachusetts: desde fines de diciembre (corrido seis meses) | Baja: **parece atrasado** |
| 81 inicio de color | 22 de marzo | Falta | — |
| 89 cosecha | 12 de abril | Chile: parte a mediados de marzo; en años secos se atrasa a abril | Media |
| 93 aborto | 24 de mayo | No es un estado de la cama | Sacarlo |

Fuentes: F3 (Chile), F8 y F9 (Massachusetts). Correr seis meses solo orienta: el clima no es el mismo.

- **Hay una contradicción dentro de la app:** plena flor el 28 de diciembre y cabeza de alfiler el 25 de enero son casi
  cuatro semanas. En las fuentes la cuaja empieza mientras aún hay flores. No cambiar la tabla sin registros propios.
- **La fecha de cosecha depende del agua**, no solo de la madurez (F3). La app no debe marcar un atraso como error.
- El problema de la semana 1, explicado en el [`README.md`](README.md), también afecta a este cultivo.

## 4. Días grado

**Aquí la app acierta, y ahora tiene respaldo.** Wisconsin usa para cranberry una base de 41 °F, que son **5 °C**, y cuenta
desde el 1 de marzo, que en el sur equivale al **1 de septiembre** (F10, F11). Son justo los valores de la app.

| Modelo | Base | Tope | Desde (corrido al sur) | Fuente |
|---|---|---|---|---|
| Wisconsin | 5 °C | 29,4 °C | 1 de septiembre | F10, F11 |
| Wisconsin, en Massachusetts | 5 °C | Sin tope o 30 °C | 7 de octubre | F12 |
| Massachusetts | 6,7 °C | No indica | 1 de julio | F12 |

- **Agregar el tope de 29,4 °C:** el calor sobre ese valor no suma. Confianza media: el tope y la fecha de partida se
  leyeron en un resumen de F11; la base, en la fuente abierta F10.
- **Cómo se aplica el tope (F19):** a la máxima del día, no a la media. Si la máxima pasa de 29,4 °C, se usa 29,4; si la
  mínima baja de 5 °C, se usa 5. Después: (máxima + mínima) ÷ 2 − 5. La app calcula media − 5, así que en los días
  con mínima bajo 5 °C suma menos que este método.
- **No pronosticar el color ni la cosecha con días grado.** Massachusetts encontró que el color no se relaciona bien con
  ellos (F20). Con otra base (4,4 °C) anota cerca de 278 °C·día al crecer las hojas y 833 °C·día al empezar el fruto,
  sin decir desde qué fecha cuenta: no mezclarlos con la base de 5 °C.

**Inicio de color.** No se encontró una fecha para Chile. En Massachusetts el rojo se forma en septiembre y la fruta
madura unos 80 días después de plena flor; Ben Lear va antes y Stevens completa el color a principios o mediados de
octubre (F20). Corrido seis meses: **color desde marzo**, y Stevens completo en la primera mitad de abril. La app usa el
22 de marzo. Confianza baja. **Cosecha:** desde marzo hasta los últimos días de junio, según dato de terreno de la
persona usuaria; la app hoy solo marca el 12 de abril.

- **Faltan los días grado de cada estado.** En 2016 Wisconsin todavía los estaba juntando (F10). No mostrar pronósticos.
- Un resumen dice que con el modelo de Massachusetts la yema blanca aparece cerca de los 56 días grado. No se abrió esa
  fuente: solo para orientar.
- Se mide **a la altura de las plantas**, no en la estación a 1,5 m: la cama es más fría de noche (F11 y supuesto).

## 5. Heladas, calor y luz

**Es el dato con mejor respaldo de la ficha.** Son temperaturas que las yemas y frutos toleran; bajo ellas hay daño. Las
variedades nuevas se comportan como Stevens y Ben Lear.

### Primavera (F1, F6)

| Estado | Código | Stevens, Ben Lear e híbridos nuevos | Early Black y Howes |
|---|---|---|---|
| Yema apretada, rojiza | 00 | −6,7 °C | −7,8 °C |
| Yema blanca | 07 | −5,6 °C | −6,7 °C |
| Yema hinchada | 08 | −3,9 °C | −5,6 °C |
| Repollo | 09 | −2,8 °C | −3,9 °C |
| Alargamiento de la yema | 11 a 19 | −1,4 a −1,1 °C | −2,8 °C |
| Cuello rugoso, gancho y flor | 51 a 69 | −1,4 a −1,1 °C | −1,4 a −1,1 °C |

### Fruto (F1, F13)

| Color del fruto | Código | Stevens | Ben Lear e híbridos nuevos |
|---|---|---|---|
| Verde | 71 a 79 | −1,1 °C | −1,1 °C |
| Blanco o apenas rosado | 81 | −2,2 °C | −2,2 °C |
| Rosado fuerte en la cara expuesta | 81 a 85 | −2,8 °C | −2,8 °C |
| Rosado fuerte entero | 85 | −3,3 °C | −3,3 °C |
| Rojo | 89 | −3,9 °C | −3,9 °C |
| Rojo oscuro | 89 | −5,0 °C | −5,0 a −4,4 °C |
| Granate | 89 | −5,6 °C | −4,4 °C |

- **La tolerancia baja entre 5 y 7 días después de entrar a un estado**, aunque la yema se vea igual: en 08 pasa a −2,8 °C
  y en 09 a −1,1 °C (F1). La app debe contar los días desde el último registro.
- **El fruto muy pasado pierde resistencia** (F1, F13).
- Ver la yema no basta para saber cuánto aguanta: en un ensayo, yemas iguales a la vista toleraron temperaturas muy
  distintas según la fecha (F14). Por eso conviene avisar con margen: **1 °C antes** del límite (supuesto).
- El color se mira desde arriba: los frutos de abajo pueden seguir blancos (F13).

### Calor y luz

- Mucho calor en floración y cuaja baja el rendimiento. El fruto crece mejor entre 16 y 30 °C (F4).
- **La sombra después de plena flor reduce la cuaja** (F4). Un ensayo en La Araucanía con Stevens llegó a lo mismo: el
  período crítico va del final de la plena flor al inicio de la cuaja. Se leyó solo el resumen (F15).
- El calor moderado de mediados de noviembre a fines de diciembre, y de mediados de abril a mediados de mayo, se asocia a
  más fruta **al año siguiente** (F4; datos de Nueva Jersey, con meses corridos al sur).

## 6. Variedades

La app trae cinco. Los pesos son promedios de Wisconsin (F7), confianza media para Chile.

| Variedad | En la app | Peso del fruto | Helada | Color |
|---|---|---|---|---|
| Stevens | Sí | 2,0 g; en Oregón, 1,5 a 1,8 g (F4) | Como Ben Lear en primavera | Tardío (F1) |
| Ben Lear | Sí | Falta | No resiste bajo −4,4 °C con fruto maduro (F13) | Temprano (F1) |
| Pilgrim | Sí | 1,6 g | Falta | Falta |
| HyRed | Sí | 1,6 g; en un ensayo, 1,2 a 1,6 g | Híbrido nuevo | Falta |
| Mullica Queen | Sí | 2,1 g | Híbrido nuevo | Falta |
| Crimson Queen | **Agregar** | 1,5 g | Híbrido nuevo | Falta |
| Sundance | Opcional | 1,9 g | Híbrido nuevo | Falta |

Agrupar Pilgrim, HyRed, Mullica Queen, Crimson Queen y Sundance con las «nuevas» para helada es supuesto.

**El peso de 1,2 g de la app** sirve como valor prudente para HyRed, pero queda corto en las demás. Propuesta: un peso por
variedad y pedir el propio cuando exista.

## 7. Mediciones

| Medición | Cómo | Cuándo | Fuente |
|---|---|---|---|
| Brotes por m² | Cortar todos los brotes de un cuadro de 30 × 30 cm; 3 por cama | 65 a 79 | F7 |
| Brotes con flor o fruto | Separar los del mismo cuadro y sacar el porcentaje | 65 a 79 | F7 |
| Flores y frutos por brote | En los brotes con flor | 65 a 75 | F4 |
| Frutos por m² | Contar en cuadros de medio pie cuadrado (unos 21,5 × 21,5 cm); 6 por cama | Desde 4 a 5 semanas después de plena flor | F7 |
| Avance de la floración | En 25 brotes por hectárea: (alfileres + frutos) ÷ (botones + flores + alfileres + frutos) | 61 a 75 | F8 |
| Color | Mirar desde arriba y anotar el color más común | 81 a 89 | F13 |

- **Dónde tomar los cuadros:** dos en cada tercio de la cama, lejos de los bordes, de malezas y de manchones dañados (F7).
- **No contar los frutos chicos de la punta del brote:** casi nunca llegan a cosecha (F7).
- La persona que ya tiene fotos puede poner un marco de tamaño conocido sobre la cama: así la foto se convierte en frutos
  por m² (supuesto).

## 8. Rendimiento

**Kilos por m² = frutos por m² × peso del fruto (g) ÷ 1.000.** Diez kilos por m² son 100 toneladas por hectárea.

Antes de poder contar frutos: **brotes por m² × porcentaje con flor × 2 frutos × peso ÷ 1.000** (F7).

La primera se probó con el ejemplo de Wisconsin: 330 frutos por pie cuadrado (3.552 por m²) de 1,2 g dan 42,6 t/ha, y la
fuente calcula 42 (F7).

### Valores de referencia

| Componente | Valor | Fuente | Confianza |
|---|---|---|---|
| Brotes por m², Searles | 2.700 a 3.200 es lo mejor | F4 | Media |
| Brotes por m², Stevens de alto rendimiento | 4.300 a 5.400 | F4 | Media |
| Brotes con flor | 27 a 33 % | F4, F7 | Alta |
| Flores por brote con flor | 3 a 5 | F4 | Alta |
| **Cuaja** | 30 % solo con insectos; 28 a 48 % según el nitrógeno | F4 | Alta |
| **Frutos por brote con flor** | 2 como promedio; las variedades nuevas pueden dar más | F4, F7 | Alta |
| Peso del fruto | 0,8 a 2,1 g según la variedad | F7, F16 | Alta |

- **Cambiar la cuaja de 80 a 35 %.** Con 80 % una cuenta en plena flor sale más del doble. El 35 es un punto medio
  (supuesto). Mejor aún: usar 2 frutos por brote con flor, porque el brote no alcanza a alimentar más (F4).
- **Quitar «plantas por hectárea» en este cultivo.** La app calcula fruto por planta × plantas; aquí debe ser por
  superficie fotografiada.
- **Un año bueno suele venir seguido de uno más bajo:** el brote que dio fruto tiende a no florecer al año siguiente (F4).
  Conviene comparar promedios de dos años.
- **La poda y el arenado bajan el rendimiento al año siguiente** y lo suben después (F4). Anotarlos en el cuaderno.
- La mayoría de los frutos que se pierden (93 %) cae **después** de empezar a crecer (F4). Contar muy temprano exagera.

### Rendimientos publicados

| Lugar | Rendimiento | Fuente | Confianza |
|---|---|---|---|
| Sur de Chile | 35 a 38 t/ha | F3 | Baja: lo declara un productor en prensa |
| Wisconsin, un ensayo de HyRed | 42 a 43 t/ha estimadas | F7 | Media |
| Oregón, Stevens | 12 t/ha sin nitrógeno a 52 con la dosis más alta | F4 | Media: muestras chicas pasadas a hectárea |

No es una recomendación de dosis: la cama de Oregón partió con una falta grave de nitrógeno.

## 9. Plagas y enfermedades

La app nunca recomienda productos: muestra qué mirar y cuándo conviene pedir ayuda.

**Ya están en la app y aplican:** 54 fichas entre plagas, malezas y enfermedades, incluidos burritos, gusano blanco, pudrición
de fruta, mancha roja de la hoja y pudrición de raíz. Es el cultivo con mejor sanidad después de frambuesa y arándano.

**No se encontró ninguna publicación chilena de plagas en cranberry.** Una revisión de 2023 dice que en el sur de Chile
la presión de insectos es mínima, pero cita un trabajo de 1997 y solo se leyó en resumen (F17).

**No copiar las plagas de Estados Unidos.** Sus guías traen límites por 25 pasadas de red para especies como *Sparganothis*,
gusano de cabeza negra, gorgojo y gusano del fruto del cranberry (F8). No se encontró evidencia de que estén en Chile. Si se
muestran, la gente las buscará en vano o confundirá otras.

**Lo que sí se puede usar es el método** (F8):

- Pasar una red de unos 30 cm, 25 veces en semicírculo por cada media hectárea, una vez por semana desde la brotación.
- Anotar qué cayó y cuántos, y guardar fotos de lo que no se conoce.
- Con dos temporadas se tendría una primera lista propia, que hoy no existe publicada.

**Abejas y abejorros:** hacen falta. El polen es pesado y no lo lleva el viento (F4). Conviene registrar la fecha en que
entran y salen las colmenas.

## 10. Contradicciones, lo que falta y qué programar

### Las fuentes no coinciden

- **Producción de Chile:** la revisión de 2023 habla de unas 97.000 toneladas al año (F17). Con 818 ha (F2) serían 119 t/ha,
  algo imposible frente a los demás datos. Con 35 a 38 t/ha saldrían unas 30.000 toneladas. No usar las 97.000.
- **Superficie:** 818 ha en el catastro de 2022 (F2) y 700 en la nota de 2024, que es de un solo productor (F3).
- **Peso de Stevens:** 2,0 g (F7) o 1,5 a 1,8 g (F4). Pesar el propio.
- **Rojo oscuro en Ben Lear:** −5,0 °C (F13) o −4,4 °C (F1). Usar −4,4 °C, el más prudente.
- **Dosis más alta en el ensayo de Oregón:** la tabla dice 80 y el texto 60 libras por acre (F4). Por eso no se cita.

### Falta

- Fechas de cada estado en La Araucanía y Los Ríos.
- Días grado de cada estado.
- Peso y rendimiento por variedad en Chile.
- Plagas presentes en camas chilenas.
- **Dos tesis chilenas que no se pudieron abrir**, porque sus sitios no aceptaron la conexión o piden verificar que uno es
  persona: cuaja y rendimiento de Stevens en La Araucanía (F15) y polinización de Pilgrim con abejas (F18). Son lo más
  valioso que falta.
- La fuente «Villata y Ribera (2019)» que cita la app: no aparece en las búsquedas.

### Para medir en terreno

1. Marcar 3 cuadros por cama y anotar cada semana cuántos brotes hay en yema, gancho, flor, alfiler y fruto.
2. En los mismos cuadros, contar flores en plena flor y frutos a las 5 semanas: así se obtiene la cuaja propia.
3. Pesar 100 frutos por variedad en la cosecha.
4. Poner un termómetro a la altura de las plantas, en la parte más baja de la cama.

### Para programar, por orden

1. Cuaja de 35 % y peso por variedad.
2. Rendimiento por m², sin plantas por hectárea.
3. Aviso de helada según el estado y el color del fruto, con 1 °C de margen.
4. Hitos 81, 85 y 89 en lugar de 89-1.
5. Estado 08 y textos corregidos de 07, 09 y 51.
6. Sacar 93 y 99 del calendario esperado y de la sugerencia automática.
7. Tope de 29,4 °C en los días grado. La base y la fecha no cambian.

## 11. Fuentes

Consultadas el 2026-12-29.

| N.º | Autor, año y título | Enlace | ¿Se abrió? | Zona |
|---|---|---|---|---|
| F1 | Universidad de Maine, 2019. Tolerancia a heladas en cranberry (tabla de DeMoranville) | [Página](https://extension.umaine.edu/cranberries/site-map/frost-tolerances/) | Sí | Massachusetts y Maine |
| F2 | Ciren y Odepa, 2024. Catastro frutícola de O'Higgins, resumen nacional | [PDF](https://bibliotecadigital.ciren.cl/server/api/core/bitstreams/40c69762-201b-4eb5-8732-f663d12b45c1/content) | Sí | Chile |
| F3 | PortalFrutícola, 2024. El éxito de la producción de cranberry en Chile | [Nota](https://www.portalfruticola.com/noticias/2024/05/06/el-exito-de-la-produccion-de-cranberry-en-chile/) | Sí | Los Ríos y La Araucanía |
| F4 | Roper, 2006. The physiology of cranberry yield. Universidad de Wisconsin | [PDF](https://wpcdn.web.wsu.edu/wp-wsucahnrs/uploads/sites/2166/2025/11/The-Physiology-of-Cranberry-Yield.pdf) | Sí | Wisconsin y Oregón |
| F5 | Odepa. Superficie frutícola por región, catastros hasta 2012 | [Página](https://www.odepa.gob.cl/?p=54073) | Sí | Chile |
| F6 | DeMoranville, 2019. Heladas de primavera en yemas de cranberry, con fotos. Universidad de Massachusetts | [PDF](https://ag.umass.edu/sites/ag.umass.edu/files/frost-tolerance-reports/spring_frost_tolerances_photo_fact_sheet_2019.pdf) | Sí | Massachusetts |
| F7 | Rojas Barros y Atucha, 2020. Cómo estimar el rendimiento en camas. Universidad de Wisconsin | [Página](https://fruit.wisc.edu/2020/08/18/guidelines-on-how-to-estimate-yield-in-beds/) | Sí | Wisconsin |
| F8 | Universidad de Massachusetts. Cranberry Chart Book: manejo de insectos | [Página](https://www.umass.edu/agriculture-food-environment/book/export/html/27012) | Sí | Massachusetts |
| F9 | Universidad de Massachusetts, 2011. Manejo del gusano del fruto del cranberry | [Página](https://www.umass.edu/agriculture-food-environment/cranberry/fact-sheets/managing-cranberry-fruitworm-2011) | Sí | Massachusetts |
| F10 | Chasen y Steffan, 2016. Días grado en cranberry. Universidad de Wisconsin | [Página](https://fruit.wisc.edu/2016/04/18/the-importance-of-degree-day-modeling-in-cranberry/) | Sí | Wisconsin |
| F11 | Steffan. Cranberry growing degree-days. Universidad de Wisconsin | [Página](https://steffan.russell.wisc.edu/?p=1968) | Solo resumen | Wisconsin |
| F12 | Universidad de Massachusetts, 2026. Días grado en cranberry | [Página](https://www.umass.edu/agriculture-food-environment/cranberry/growing-degree-days) | Sí | Massachusetts |
| F13 | DeMoranville, 2019. Tolerancia a heladas del fruto. Universidad de Massachusetts | [Página](https://www.umass.edu/agriculture-food-environment/cranberry/fact-sheets/frost-tolerances-of-cranberry-fruit-2019) | Sí | Massachusetts |
| F14 | Universidad de Wisconsin, 2020. Preguntas sobre tolerancia a heladas | [Página](https://fruit.wisc.edu/2020/05/13/frequently-wondered-questions-in-frost-tolerance/) | Sí | Wisconsin |
| F15 | Robinson, 2009. Sacarosa y sombra en la cuaja de cranberry Stevens. Tesis, Universidad de Chile | [Registro](https://repositorio.uchile.cl/handle/2250/112439) | Solo resumen | La Araucanía |
| F16 | Roper, 1991. Leaf area and fruiting efficiency of cranberry cultivars | [PDF](https://journal.americanpomological.org/index.php/jofaps/article/download/1883/1887/4125) | En parte | Wisconsin |
| F17 | Ben-Zvi y Rodriguez-Saona, 2023. Advances in cranberry insect pest management | [Artículo](https://www.frontiersin.org/articles/10.3389/fagro.2023.1006106) | Solo resumen | General |
| F18 | Silva, 2006. Polinización de cranberry Pilgrim con abejas. Tesis, Universidad Austral de Chile | [PDF](http://cybertesis.uach.cl/tesis/uach/2006/fas586d/doc/fas586d.pdf) | No: el sitio no respondió | Sur de Chile |
| F19 | Universidad de Wisconsin. Cómo se calculan los días grado en cranberry | [Página](https://fruit.wisc.edu/?p=11280) | Sí | Wisconsin |
| F20 | Sandler y DeMoranville (eds.), 2008. Cranberry production guide. Universidad de Massachusetts | [PDF](https://www.umass.edu/agriculture-food-environment/sites/ag.umass.edu/files/pdf-doc-ppt/cranberry_production_guide.pdf) · [Ciclo de la planta](https://www.umass.edu/agriculture-food-environment/sites/ag.umass.edu/files/pdf-doc-ppt/nathist.pdf) | Sí | Massachusetts |
