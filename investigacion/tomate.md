# Ficha: tomate (*Solanum lycopersicum*)

- **Estado:** en curso. Escala BBCH, calendario, temperaturas, rendimiento, umbrales y sanidad se pueden programar.
  Faltan los días grado por etapa, los híbridos actuales y fechas medidas de La Araucanía al sur.
- **Última revisión:** 2026-12-29
- **Zona a la que aplica:** Chile central y centro-sur; hacia el sur, sobre todo invernadero.
- **Resumen:** se parece a la frutilla: tiene flores, frutos verdes y frutos maduros **a la vez**, y se cosecha muchas
  veces. Todo se cuenta por **racimo**. La app debe pedir el sistema (invernadero, aire libre o industrial), porque
  cambian la fecha, el largo del cultivo y la cosecha.

Los números F1, F2… remiten a la sección 11. Confianza: **Alta**, **Media** o **Baja** (reglas en
[`PLANTILLA.md`](PLANTILLA.md)). «Supuesto» marca lo deducido aquí.

**Palabras que se repiten:** el **plantín** es la planta chica del almácigo, lista para trasplantar. El **eje** es cada
tallo que se deja crecer; una planta puede tener uno o varios. **Determinado** es el tomate que deja de crecer solo
(«botado»); **indeterminado**, el que sigue creciendo y se guía hacia arriba. **Despunte** es cortar la punta del eje.

## 1. Identidad

| Campo | Valor | Fuente | Confianza |
|---|---|---|---|
| Clave | `tomate` | app | — |
| Nombre científico | *Solanum lycopersicum*; antes *Lycopersicon esculentum* | F4 | Alta |
| Tipo | Hortaliza de fruto; se cultiva como anual, casi siempre por trasplante | F2, F4 | Alta |
| Superficie en Chile | Unas 13.900 ha entre fresco e industrial | F2 | Media (cifra de 2011 a 2013) |
| Rendimiento promedio | 63 t/ha, fresco e industrial juntos | F2 | Media (misma fecha) |
| Datos que la app debe pedir | **Sistema**, **fecha de trasplante**, variedad, hábito, ejes por m² y si es injertado | F2, F3 | Supuesto |

Un resumen de prensa da 13.058 ha y 909.867 t en 2024. No se abrió la fuente; solo muestra que el orden no cambió.

### El sistema manda

| Sistema | Hábito | Cosecha | Fuente |
|---|---|---|---|
| Invernadero | Indeterminado, guiado | Muchas pasadas | F3 |
| Aire libre guiado («emparronado») | Indeterminado | Muchas pasadas | F2 |
| Aire libre botado | Determinado | Pocas pasadas (supuesto) | F2 |
| Industrial | Determinado | **Una sola**, con máquina | F4 |

## 2. Escala BBCH

Escala con nombres propios y los hitos marcados: **[`tomate_bbch.csv`](tomate_bbch.csv)** (63 estados). Fuente: Feller
et al. (1995), en la monografía BBCH (F1). Confianza alta. La misma escala incluye pimentón, ají y berenjena, pero ahí se
cuentan flores y frutos en vez de racimos.

- **No usa el 3 ni el 4.**
- El 5, el 6 y el 7 **cuentan racimos**: 53 es el tercer racimo visible, 63 el tercero con su primera flor abierta y
  73 el tercero con su primer fruto de tamaño típico.
- El 8 es el porcentaje de frutos con color maduro: 81 es 10 %, 85 es 50 % y 89, todos.
- El 2 (brotes laterales) no hace falta en tomate guiado a un eje: la propia escala lo dice.
- Con más de 9 racimos la escala pasa a tres cifras (610 es el décimo racimo en flor). En invernadero es común
  pasar de 9, así que conviene **guardar el número de racimo aparte** y no agregar códigos de tres cifras (supuesto).

**Hitos para informes:** 09 emergencia, 13 tercera hoja, 51 primer racimo, 61 primera flor, 71 primer fruto formado,
81 empieza a madurar, 88 cosecha industrial, 89 todo maduro y 99 cosechado.

### Qué cambia en la app

| Qué | Por qué |
|---|---|
| Anotar dos racimos por visita: el más alto en flor y el que se está cosechando | Un solo estado no describe la planta |
| Contar desde el trasplante, no desde la siembra | El plantín llega con varias hojas |
| Permitir varias cosechas y sumar kilos | Salvo en industrial |
| Aceptar el salto de 19 o 29 a 51 | La escala no usa el 3 ni el 4 |

## 3. Calendario

### Cuándo se trasplanta y se cosecha

| Zona y sistema | Trasplante | Cosecha | Fuente | Confianza |
|---|---|---|---|---|
| O'Higgins, industrial | Desde la primera semana de octubre | Fines de enero en adelante | F4 | Alta |
| Maule y norte de Ñuble, industrial | Hasta noviembre | Hasta principios de abril | F4 | Alta |
| Zona central, aire libre | Falta | Fines de noviembre a principios de abril | F2 | Alta |
| Secano de O'Higgins, invernadero | Julio a agosto | Falta | F6 | Media |
| Ñuble, invernadero sin calefacción | 30 de septiembre (ensayo) | 19 de diciembre a 5 de abril | F7 | Media (1994-95) |
| Zona centro-sur, aire libre | Ventana corta: el cultivo va de diciembre a marzo | — | F8 | Media |
| Los Ríos | Se recomienda invernadero | Falta | F8 | Media |
| Aysén, invernadero en zona de microclima | Desde la segunda quincena de octubre | Hasta fines de marzo | F9 | Media (2001) |

En el ensayo de Ñuble, la cosecha se repartió así: 1 % en diciembre, 29 % en enero, 40 % en febrero, 20 % en marzo y
10 % en abril (F7).

### Cuánto demora desde el trasplante

| Etapa | Días | Fuente |
|---|---|---|
| Empieza la floración | 20 a 40 | F5 |
| Racimos con flor a fruto formado | 32 a 48 | F2 |
| Fruto cuajado a maduro | 40 a 50 desde la cuaja | F4 |
| Inicio de cosecha, aire libre | Cerca de 76 a 80 | F2, F5 |
| Fin de cosecha, aire libre | Cerca de 90 | F2 |
| Fin del cultivo, invernadero | Cerca de 130 | F3 |
| Industrial precoz | 105 a 110 | F4 |
| Industrial intermedio | 110 a 115 | F4 |

El plantín se trasplanta con 3 a 4 hojas verdaderas (F8), o con 4 a 6 en industrial (F4). Pasado de tiempo en el almácigo,
pierde fuerza y rinde menos (F8): la app puede avisar si el trasplante se atrasa.

## 4. Días grado

**No hay valores por etapa que se puedan programar.**

- La base más citada es 10 °C. INIA dice que el tomate detiene su crecimiento entre 10 y 12 °C (F2, F4). Usar 10 °C es
  razonable (supuesto, confianza media).
- Una tesis chilena de 2016 midió variedades industriales: una necesitó 124,1 días grado y 41 días para florecer. Solo se
  leyó el resumen, que no dice la temperatura base (F10). No usarlo.
- Mientras falten, conviene usar los **días desde el trasplante** de la sección 3.

Lo que sí hay son los días grado de su plaga principal: ver «Polilla del tomate» en la sección 9.

## 5. Heladas, calor y agua

| Situación | Valor | Fuente | Confianza |
|---|---|---|---|
| Se hiela la planta | −2 °C en una fuente; bajo 0 °C en otra | F2, F9 | Media: se contradicen |
| Deja de crecer | 10 a 12 °C | F2, F4 | Alta |
| Crece bien | 18 a 25 °C | F2 | Alta |
| Noche fría en floración | Bajo 10 °C hay frutos deformes; bajo 13 °C cuaja mal | F2, F3 | Alta |
| Calor en floración | Más de 35 °C caen flores | F3 | Alta |
| Color del fruto | El rojo se forma entre 10 y 29 °C; mejor 21 a 27 °C | F4 | Alta |
| Fruto verde con frío | Bajo 10 °C puede no madurar bien; bajo 4,5 °C se pudre | F4 | Media |
| Sol directo en el fruto | Más de 35 °C causa golpe de sol | F4 | Media |
| Humedad del aire | 60 a 80 %; para polinizar, 60 a 70 % | F2, F3 | Alta |
| Agua, industrial por goteo | 5.000 a 6.300 m³/ha por temporada | F5, F11 | Alta (zona central) |

- **Aviso de helada propuesto:** 0 °C desde el trasplante hasta la última cosecha (supuesto). Es el límite más prudente.
- **El invernadero sin calefacción también se hiela.** En Ñuble hubo heladas adentro en tres inviernos seguidos (F7).
- **Fuera del invernadero no sirve la temperatura de la estación** para saber qué pasa adentro. La app debe pedir un
  termómetro interior o decir que el dato es de afuera (supuesto).
- **Más demanda de agua:** entre los 60 y 110 días desde el trasplante (F5). En industrial se baja el riego a la mitad en
  las últimas tres semanas para mejorar el color (F11).

## 6. Variedades

Los híbridos cambian rápido y las fuentes nombran pocos vigentes. Conviene dejar escribir la variedad a mano y pedir el
**hábito** y la **resistencia** de una lista.

| Variedad | Uso | Dato | Fuente | Confianza |
|---|---|---|---|---|
| FA-144 | Invernadero | 26,4 kg/m² en Ñuble, 1994-95 | F7 | Media (antigua) |
| Vita | Invernadero | 22 frutos y 3,2 kg por planta en Aysén | F9 | Media (antigua) |
| Fortaleza | Invernadero | 18 frutos y 2,5 kg por planta en Aysén | F9 | Media (antigua) |
| Max | Invernadero | 19 frutos y 2,3 kg por planta en Aysén | F9 | Media (antigua) |
| Colono, Margarita, Alamina | Aire libre, botado | Nombradas en la ficha de costos de O'Higgins 2024-25 | F12 | Media, sin datos |

INIA tiene además un catálogo de variedades antiguas, con su hábito y frutos por racimo (F13), y trabajos sobre el tomate
Limachino. Quedan para una segunda vuelta.

**Letras de resistencia en el sobre de semillas** (F13): V verticilosis, F y FF fusariosis (razas 1 y 2), N nematodos,
T virus del mosaico del tabaco, A *Alternaria* y St *Stemphylium*. La app puede guardarlas y bajar el aviso de esa
enfermedad, sin apagarlo (supuesto).

## 7. Mediciones

| Medición | Cómo | Cuándo | Fuente |
|---|---|---|---|
| Ejes por m² | Contar ejes en una superficie medida | Un mes después del trasplante | F2, F3 |
| Racimos por eje | Contar en 10 a 20 ejes al azar | Hasta el despunte | F2, F14 |
| Flores y frutos por racimo | Contar en los mismos ejes | 61 a 79 | F2 |
| Racimo más alto en flor | Número de racimo | Cada semana | Supuesto |
| Peso medio del fruto | Pesar 20 frutos de cada cosecha | 81 a 89 | Supuesto |
| Kilos por pasada | Sumar todas las cosechas | 81 a 99 | Supuesto |
| Frutos rojos | Porcentaje, en industrial | 85 a 89 | F4 |
| Flores marcadas por abejorros | Porcentaje de flores abiertas con marca | Floración, en invernadero | F3 |

## 8. Rendimiento

### Valores que INIA considera buenos

| Componente | Aire libre | Invernadero |
|---|---|---|
| Ejes por m² | 2,8 a 3,3 | 3,3 |
| Racimos por planta o eje | 7 a 10 | 8 a 9 |
| Flores por racimo | 4 a 5 | 4 a 5 |
| Frutos cuajados por racimo | 4 a 5 | 4 a 5 |
| Producción | 15 a 18 kg/m² | 5 a 6 kg por eje |

Fuentes: F2 (aire libre, Quillota) y F3 (invernadero). Confianza alta como **meta de un cultivo bien llevado**, no como
promedio.

**Kilos por m² = ejes por m² × racimos por eje × frutos por racimo × peso del fruto (g) ÷ 1.000**

La fórmula es supuesta. Con los valores de invernadero (3,3 × 8,5 × 4,5) y frutos de 145 g da 18,3 kg/m², lo mismo que
3,3 ejes de 5,5 kg. En Aysén los frutos pesaron entre 94 y 146 g, según la variedad (calculado de F9).

- **La cuaja fija del 80 % de la app no conviene.** Aquí se ralea: se sacan flores y frutos sobrantes hasta dejar 4 o 5
  por racimo (F2, F3). Lo que sirve es contar frutos después del raleo.
- El fruto pesa menos en los racimos altos si la planta está débil: por eso conviene pesar en cada cosecha (supuesto).
- El número de racimos se decide al **despuntar**. La app debe preguntar cuántos racimos se dejarán.

### Rendimientos medidos

| Sistema y zona | Rendimiento | Fuente | Confianza |
|---|---|---|---|
| Promedio nacional, todos los sistemas | 63 t/ha | F2 | Media |
| Invernadero, zona central | 120 a 180 t/ha | F9 | Media (2001) |
| Invernadero, Ñuble | 264 t/ha (26,4 kg/m²) | F7 | Media: un ensayo de 144 m² |
| Invernadero, Aysén | 50 a 89 t/ha | F9 | Media (2000) |

### Cuándo cosechar

- **Industrial:** cuando 80 a 85 % de los frutos está rojo y no más del 5 % está pasado (F4). Equivale al 88.
- **Fresco:** se puede partir cuando 5 a 10 % de los frutos toma color rosado o amarillo (F6), cerca del 81.

## 9. Plagas y enfermedades

La app nunca recomienda productos: muestra qué mirar y cuándo conviene pedir ayuda.

**Ya están en la app y aplican:** pulgones, trips, pudrición gris (*Botrytis*), verticilosis y pudrición de raíz por
*Phytophthora*. **Ya pedidas en otras fichas:** gusanos cortadores ([frutilla](frutilla.md)), gusano del choclo, que aquí
daña el fruto ([maíz](maiz.md)), y tizón tardío ([papa](papa.md)).

### Faltan en la app

| Nombre | Qué se ve | Cuándo | Fuente | Prioridad |
|---|---|---|---|---|
| **Polilla del tomate** (*Tuta absoluta*) | Galerías transparentes en hojas; hoyos en brotes y frutos | Todo el cultivo | F2, F14 | Alta |
| **Mosquita blanca** (*Trialeurodes vaporariorum*) | Adultos blancos bajo las hojas nuevas; melaza y hongo negro | Todo el cultivo | F2 | Alta |
| **Cancro bacteriano** (*Clavibacter michiganensis*) | Marchitez de hojas de un lado; tallo café por dentro; avanza por la hilera | Desde el trasplante | F13, F15 | Alta |
| **Virus rugoso** (ToBRFV) | Mosaico en hojas; frutos con manchas, rugosos o a medio madurar | Todo el cultivo | F16, F17 | Alta: ver abajo |
| Tizón temprano (*Alternaria solani*) | Manchas café con anillos, primero en hojas de abajo | 19 a 89 | F2, F13 | Alta |
| Pudrición negra (*Alternaria alternata*) | Falta la descripción | 81 a 89 | F5 | Media: importa en industrial |
| Oídio (*Leveillula*, *Oidium*) | Manchas amarillentas con polvo blanco | 51 a 89 | F2 | Media |
| Peca bacteriana (*Pseudomonas syringae*) | Puntos negros con borde amarillo; con 18 a 24 °C y humedad | 13 a 89 | F13 | Media |
| Fusariosis (*Fusarium oxysporum*) | Hojas amarillas de un solo lado; tallo café rojizo por dentro | Después de 61 | F13 | Media |
| Peste negra o bronceado (TSWV) | Hojas enrolladas con manchas oscuras; planta enana; la llevan trips | Todo el cultivo | F18 | Media |
| Mosca minadora (*Liriomyza huidobrensis*) | Puntos blancos y galerías angostas en hojas | Todo el cultivo | F2 | Media |

Los códigos de «Cuándo» son supuestos, sacados de la descripción de cada fuente.

**La pudrición de la punta del fruto** no es una enfermedad: es falta localizada de calcio. En Ñuble fue la principal causa
de descarte desde marzo (F7). Conviene una ficha aparte de daños que no son plaga.

**Cómo no confundir:** la marchitez de cancro, fusariosis y verticilosis se parece mucho. La app debe mostrar las tres y
decir que solo un laboratorio lo confirma (F13).

### Virus rugoso: contactar al SAG

- El SAG lo clasifica como plaga cuarentenaria **ausente, con medidas de emergencia** (F17).
- En noviembre de 2025 se denunció en cuatro lotes de semilla de **pimentón** producidos en Quillota y guardados en San
  Vicente de Tagua Tagua. Los lotes se destruyeron y el SAG informa que no hay nuevas detecciones (F17).
- La resolución 1832 de marzo de 2026 obliga a eliminar plantas y semillas positivas, y a dejar el suelo en cuarentena
  (F16).
- **Las fuentes parecen contradecirse:** una ficha de INIA de 2025 dice que no está en Chile (F19). Es anterior a la
  denuncia.
- **En la app:** ante síntomas, decir «no muevas plantas ni herramientas y avisa al SAG». También conviene anotar el
  vivero y el lote de la semilla o del plantín. La situación puede cambiar: revisar la página del SAG antes de publicar.

### Umbrales

| Plaga | Límite | Fuente | Confianza |
|---|---|---|---|
| Polilla, trampa con feromona | 70 machos al día sin daño; 50 con 6 % de plantas con huevos o larvas; 25 con 10 % | F2, F3 | Alta |
| Polilla, invernadero | 25 machos al día **y** más de 10 % de folíolos con galerías activas o huevos | F14 | Alta |
| Mosquita blanca | 1 ninfa en folíolos de brotes nuevos | F2, F3 | Alta |
| Gusanos del fruto y cortadores | 2 % de frutos dañados en el primer racimo y 4 larvas en 100 plantas | F2 | Media |
| Tizón temprano | No pasar de 5 % de incidencia | F2 | Media |
| Oídio | 10 % de plantas | F20 | Media (Arica) |
| Cancro bacteriano | Ninguna planta enferma | F3 | Alta |

- **Trampas:** la captura diaria es el total dividido por los días entre revisiones. Ejemplo: 175 machos en 7 días son
  25 al día (F14).
- **Cuántas trampas:** 4 por hectárea al aire libre (F2) y 1 cada 2.500 m² en invernadero (F14); otra guía de INIA pide 16
  por hectárea en invernadero (F3).
- Un trabajo de 1987 usaba 100 machos diarios por tres días. Los límites actuales son más estrictos: usar esos.

### Polilla del tomate: se puede calcular una generación

| Paso | Base | Días grado | Fuente |
|---|---|---|---|
| Adulto hasta poner huevos | — | 140 | F21 |
| Huevo a larva | 7,0 °C | 103,2 | F21 |
| Larva a pupa | 7,6 °C | 239,2 | F21 |
| Pupa a adulto | 9,1 °C | 118,2 | F21 |
| **Total** | | **600,6** | F21 |

Sirve para decir «conviene revisar esta semana», partiendo de un aumento en las trampas. Cada paso tiene su propia base:
no usar una sola para todo. Confianza media: son datos chilenos de 1997 y no se probaron en el sur.

### Alerta de tizón temprano: todavía no

INIA probó en Chile el modelo TOMCAST, que suma puntos según temperatura y horas de hoja mojada (F22). No conviene
programarlo: la fuente no da el puntaje con que se avisa, y su tabla trae saltos que parecen error de imprenta. Además pide
un sensor de hoja mojada.

## 10. Contradicciones, lo que falta y qué programar

### Las fuentes no coinciden

- **Helada:** −2 °C (F2) o bajo 0 °C (F9). Propuesta: avisar en 0 °C.
- **Crecimiento:** 18 a 25 °C (F2) o 25 a 30 °C (F4). La segunda parece de día; mostrar 18 a 30 °C.
- **Trampas en invernadero:** 4 o 16 por hectárea (F14, F3). Dejar que la persona anote cuántas tiene.
- **Densidad en Aysén:** la fuente recomienda 40.000 plantas por hectárea, pero sus rendimientos calzan con unas 27.800
  (F9). No usar esa cifra.

### Falta

- Días grado por etapa, con su base y fecha de inicio.
- Fechas y rendimiento de La Araucanía y Los Lagos.
- Híbridos vigentes, con hábito y resistencia.
- Rendimiento actual del tomate industrial: solo se vio en un resumen (93,8 t/ha en 2023-24, sin comprobar).
- Malezas. INIA dice que las primeras 5 a 6 semanas son las más dañinas (F5).
- Nematodos y arañita o ácaro del bronceado: INIA los nombra, pero falta describirlos.

### Para medir en terreno

1. Marcar 10 ejes y anotar cada semana el racimo más alto en flor y el que se cosecha.
2. Anotar trasplante, primera flor, primera cosecha y última cosecha durante dos temporadas.
3. Poner un termómetro con mínima y máxima dentro del invernadero.
4. Pesar 20 frutos por cosecha, para tener el peso real por variedad.

### Para programar, por orden

1. Escala de 63 estados y número de racimo aparte.
2. Sistema, fecha de trasplante, hábito y ejes por m² al crear el cuartel.
3. Varias cosechas por cuartel, con suma de kilos (igual que frutilla).
4. Fichas de polilla, mosquita blanca, cancro y virus rugoso, con su aviso de contactar al SAG.
5. Registro de trampas con cálculo de machos por día y los límites de INIA.
6. Avisos de helada (0 °C), frío nocturno en flor (bajo 13 °C) y calor (sobre 35 °C).
7. Rendimiento por racimos y frutos, después del raleo.

## 11. Fuentes

Consultadas el 2026-12-29.

| N.º | Autor, año y título | Enlace | ¿Se abrió? | Zona |
|---|---|---|---|---|
| F1 | Meier (ed.), 2001. Monografía BBCH: hortalizas de fruto (Feller et al. 1995) | [PDF](https://www.masaf.gov.it/flex/AppData/WebLive/Agrometeo/MIEPFY800/BBCHengl2001.pdf) | Sí | General |
| F2 | Torres (ed.), 2017. Manual de cultivo del tomate al aire libre. INIA, Boletín 376 | [PDF](https://biblioteca.inia.cl/server/api/core/bitstreams/fb9b5fbe-f77d-4447-9b83-b5ef9c0b874c/content) | Sí | Chile |
| F3 | Torres (ed.), 2017. Manual de cultivo del tomate bajo invernadero. INIA, Boletín 377 | [PDF](https://biblioteca.inia.cl/server/api/core/bitstreams/9848a8ba-0ac2-4841-ae43-4e5551d83618/content) | Sí | Chile |
| F4 | Saavedra y otros, 2019. Hortalizas para procesamiento agroindustrial. INIA, Boletín 411 | [PDF](https://biblioteca.inia.cl/server/api/core/bitstreams/faa54772-fe62-4d8e-a15b-0d070edd523d/content) | Sí | O'Higgins a Ñuble |
| F5 | Arredondo, 2016. Cultivo de tomate industrial en Chile. INIA, Boletín 338 | [PDF](https://biblioteca.inia.cl/server/api/core/bitstreams/f2f8202d-b93f-49e5-8a4f-30b9f085057f/content) | Sí | Zona central |
| F6 | Lobos y otros, 2022. Producción de hortalizas bajo invernadero. INIA | [PDF](https://biblioteca.inia.cl/server/api/core/bitstreams/ff339f0b-a36f-481e-ad79-c629229a407d/content) | Sí | Secano de O'Higgins |
| F7 | González. Hortalizas bajo invernadero frío en la zona centro sur. INIA Quilamapu | [Texto](https://biblioteca.inia.cl/server/api/core/bitstreams/47835f2e-aa78-40d0-8301-5fa3d0036aaa/content) | Sí | Ñuble |
| F8 | Vargas y Céspedes, 2020. Estrés por trasplante tardío en tomate. INIA Remehue, Ficha 102 | [PDF](https://biblioteca.inia.cl/server/api/core/bitstreams/af6ed739-94af-4a67-9ddd-a7623220181d/content) | Sí | Los Ríos |
| F9 | Teuber, 2001. Cultivo del tomate en Aysén. INIA Tamel Aike, Informativo 4 | [PDF](https://biblioteca.inia.cl/server/api/core/bitstreams/e47050fc-21c1-410e-8b5c-943b7438c378/content) | Sí | Aysén |
| F10 | Aliaga, 2016. Requerimientos térmicos del tomate determinado. Tesis, U. Santo Tomás | [Registro](https://biblioteca.inia.cl/handle/20.500.14001/62651) | Solo resumen | Chile |
| F11 | Antúnez y otros, 2022. Riego para tomate industrial. INIA, Ficha 202 | [PDF](https://biblioteca.inia.cl/server/api/core/bitstreams/d72cef9e-d03e-422b-b016-38f4ff8eab32/content) | Sí | Coquimbo a Metropolitana |
| F12 | Odepa, 2026. Ficha de costo: tomate, O'Higgins | [Página](https://www.odepa.gob.cl/?p=150130) | Sí | O'Higgins |
| F13 | INIA, 2019. Variedades antiguas de tomate en el Maule, Boletín 398 (cap. 2: Millas y Castillo) | [PDF](https://biblioteca.inia.cl/server/api/core/bitstreams/0786b04f-ce99-46b0-95fc-9c29d2fb1e14/content) | Sí | Maule |
| F14 | Layana y Salas, 2019. Monitoreo de la polilla en tomate protegido. INIA, Ficha 10 | [PDF](https://biblioteca.inia.cl/server/api/core/bitstreams/66e021b9-fc2f-43af-8609-4182b4fa50d5/content) | Sí | Atacama |
| F15 | Mendoza. Cancro bacteriano en tomates bajo invernadero | [PDF](https://biblioteca.inia.cl/server/api/core/bitstreams/f667f652-8f56-4766-b0c3-f0a818eedde5/content) | Sí | Quillota y Limache |
| F16 | SAG, 2026. Resolución exenta 1832, medidas de emergencia por ToBRFV | [PDF](https://www.sag.gob.cl/sites/default/files/Res%201832_2026_ToBRFV.pdf) | Sí | Chile |
| F17 | SAG. Tomato brown rugose fruit virus (ToBRFV) | [Página](https://www.sag.gob.cl/ambitos-de-accion/tomato-brown-rugose-fruit-virus-tobrfv) | Sí | Chile |
| F18 | Meza y otros, 2015. Manejo de enfermedades en tomate. INIA, Informativo 52 | [PDF](https://biblioteca.inia.cl/server/api/core/bitstreams/37839186-d824-4055-b571-c3104e408d9a/content) | Sí | Chile |
| F19 | Madariaga, 2025. Virus del fruto rugoso café del tomate. INIA, Ficha 280 | [PDF](https://biblioteca.inia.cl/server/api/core/bitstreams/72beb766-6cba-419d-9b2c-78ad8f777384/content) | Sí | Chile |
| F20 | Rojas y Sepúlveda, 2010. Enfermedades en tomate. INIA Ururi, Informativo 38 | [PDF](https://biblioteca.inia.cl/server/api/core/bitstreams/14654efe-92c7-49a2-a2d5-9446a119d134/content) | Sí | Arica |
| F21 | INIA, 2009. Uso de grados días en plagas. Tierra Adentro 86 (datos de Barrientos y otros, 1997) | [PDF](https://biblioteca.inia.cl/server/api/core/bitstreams/3654a254-43ae-4cde-89a4-f5c9a1aa4ae1/content) | En parte | Chile |
| F22 | INIA, 2016. Sistemas de alerta temprana para alternaria en tomate, Boletín 338 | [PDF](https://biblioteca.inia.cl/server/api/core/bitstreams/ce8236d3-1dfd-4a88-bfdb-93c81c62ffea/content) | Sí | Zona central |
