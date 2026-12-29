# Ficha: frambuesa (*Rubus idaeus*)

- **Estado:** en curso. Es una **revisión de lo que la app ya hace**. Escala, base térmica, inicio del conteo, calendario
  hasta la floración, umbrales y variedades tienen respaldo. Falta un dato medido de cuaja.
- **Última revisión:** 2026-12-29
- **Zona a la que aplica:** centro-sur de Chile; lo más medido es Vilcún, La Araucanía.
- **Resumen:** la app está bien encaminada. Tres cosas por corregir: la **maduración esperada está dos a tres semanas
  atrasada**, el **peso de 4 g** no sirve para todas las variedades, y las variedades de **dos cosechas** necesitan llevar
  por separado la caña de dos años y la del año.

Los números F1, F2… remiten a la sección 11. Confianza: **Alta**, **Media** o **Baja** (reglas en
[`PLANTILLA.md`](PLANTILLA.md)). «Supuesto» marca lo deducido aquí.

**Palabras que se repiten:** la **caña de dos años** (floricaña) nació la temporada anterior, da fruta y muere. La **caña
del año** (primocaña, retoño o hijuelo) nace en la primavera actual. El **lateral** es el brote con flores que sale de la
caña. **Remontante** es la variedad que da dos cosechas: una en cada tipo de caña.

## Veredicto de los valores sin fuente

| Valor de la app | Veredicto | Propuesta | Por qué | Confianza |
|---|---|---|---|---|
| Base de 5 °C | **Respaldado** | No cambiar | Es la base que usó un estudio de frambuesa remontante; otro usó 6 °C (F1) | Media |
| Conteo desde el 1 de septiembre | **Respaldado** | No cambiar | En Vilcún las yemas brotan entre fines de agosto y la primera semana de septiembre (F2) | Alta |
| Fruto de 4,0 g | **Dudoso** | Un peso por variedad | Va de 2,0 g en Heritage a cerca de 6 g en Lagorai Plus | Alta |
| Cuaja de 80 % | **Dudoso** | Dejar 80 %, avisar que es supuesto y pedir la propia | Ninguna fuente leída da un porcentaje | Baja |
| Calendario hasta floración | **Respaldado** | No cambiar | Calza con Vilcún (F2) | Alta |
| Calendario de maduración | **Atrasado** | Adelantar 2 a 3 semanas | INIA cosecha desde mediados de diciembre (F2, F3, F4) | Alta |

## 1. Identidad

| Campo | Valor | Fuente | Confianza |
|---|---|---|---|
| Clave | `frambuesa` | app | — |
| Nombre científico | *Rubus idaeus* | F5 | Alta |
| Superficie en Chile | 2.063 ha: 1.100 en Ñuble, 558 en Maule, 150 en La Araucanía y 122 en Los Ríos (2022) | F6 | Alta |
| Variedad más plantada | Heritage, sobre el 80 % | F5 | Media (2017) |
| Datos que la app debe pedir | Variedad, **una o dos cosechas**, distancia entre hileras, cañas por metro y cubierta | F5, F7 | Supuesto |

El catastro solo cuenta huertos de media hectárea o más, y en frambuesa muchos son más chicos (F6, F5).

## 2. Escala BBCH

La escala original es de **Schmid, Höhn, Graf y Höpli (2001)**, de Suiza (F8). **Ya se leyó completa** y la app se comparó
código por código. Resultado: de los 64 estados de la app, **42 son de la escala original** y 22 son agregados.

**Una corrección:** el código dice que la escala viene de «Meier (2001)». Esa monografía **no incluye frambuesa** (F9). Hay
que citar a Schmid et al. (2001).

La comparación está en **[`frambuesa_bbch.csv`](frambuesa_bbch.csv)**: dice si cada estado está en el original y qué cambio
necesita. Los códigos 14 y 15 no salen en la tabla del artículo, pero sí en su texto.

### Lo que no coincide

| Código | Hoy en la app | En la escala original | Propuesta | Confianza |
|---|---|---|---|---|
| **65** | «**Final** de la floración: 50 %» | **Plena** floración: 50 % de las flores abiertas o ya sin pétalos | Corregir el texto | Alta |
| **09**, laterales | «Orejas de ratón» | **Puntas verdes** | Corregir el texto | Alta |
| **08** | «Puntas verdes» | No existe: ese estado es el 09 | No ofrecerlo más | Alta |
| **87** | «Mayoría de frutos con color; cosecha principal» | No existe. Del 85 pasa al 89 y de ahí al 891 | No ofrecerlo más | Alta |
| **82 y 83** | Fruto verde claro, fruto blanquecino | No existen. El 81 ya es el primer cambio de color | Van **después** del 81, pero describen fruta **menos** madura: no ofrecerlos | Alta en el orden |
| 69 | «La mayoría de las flores… fructifican» | Más del **90 %** muestra fruto cuajado | Agregar el 90 % | Alta |
| 31 a 38 | «10 % (25 cm)»… | Trae los centímetros en 31, 33 y 36, pero mide en **porcentaje**, porque la altura cambia con la variedad y el lugar | Dejar el porcentaje como criterio y los cm solo como ejemplo | Alta |
| 99 | «Cosecha» | Es la **fruta ya cosechada**, no una etapa de la planta | No usarlo para el avance | Alta |

**Agregados que no molestan:** 01, 03, 19, 30, 32, 34, 35, 37, 38, 67, 70, 72, 74, 76, 78, 80, 84 y 86. Son pasos intermedios.
Se pueden conservar, pero al comparar con otros estudios hay que usar el estado original más cercano.

### Lo que el artículo confirma

- **891 a 899** cuentan fruta **cosechada**, y la cosecha empieza en el **89**. El hito «fruta madura (10 %)» debería
  llamarse «10 % cosechado».
- **Los porcentajes** pueden ser de una planta o de todo el cuartel. La app debe decir cuál usa.
- **Si hay varias etapas a la vez, se anota la más avanzada**, o la que importa para la labor del día. En una planta
  puede haber cuatro, y en las remontantes hasta cinco.
- **Los dos tipos de caña se pueden anotar en paralelo.** Es lo que se propone más abajo.
- La escala no usa el 2 ni el 4.
- **Arañitas:** recomienda la primera revisión entre el 14 y el 16.

El artículo también nombra dos plagas europeas, la mosquita de la caña (*Resseliella theobaldi*) y el escarabajo del
frambueso (*Byturus tomentosus*). Ningún documento chileno leído las menciona: no cargarlas.

**Decidido el 2026-12-29:** 08, 82, 83 y 87 dejan de ofrecerse al anotar. Lo ya guardado se conserva y se sigue mostrando.

**Ningún cambio obliga a convertir códigos guardados**: ver la sección 10.

**Hitos para informes:** 07 brotación, 51 botón visible, 61 inicio de flor, 65 plena flor, 71 cuaja, 81 inicio de color, 89
empieza la cosecha, 891 10 % cosechado, 895 mitad cosechada y 899 fin.

### Caña de dos años y caña del año

| Tipo de variedad | Qué se sigue | Ejemplo |
|---|---|---|
| Una cosecha | Laterales de la caña de dos años; la caña del año solo crece (30 a 39) y descansa (91 a 97) | Meeker |
| Dos cosechas | **Las dos a la vez** | Heritage |

En enero, una remontante puede estar en **899 en la caña de dos años y en 61 en la caña del año** (F2). Con un solo estado,
el segundo registro parece un retroceso. Propuesta: agregar un campo «tipo de caña» a cada observación.

## 3. Calendario

### Caña de dos años: la app contra lo medido en Vilcún

La semana 1 de este calendario es la del 7 de septiembre. Pasado a fechas:

| Estado | Fecha en la app | Medido por INIA | Veredicto |
|---|---|---|---|
| 07 brotación | 7 de septiembre | Última semana de agosto a primera de septiembre (F2) | Bien |
| 61 inicio de flor | 2 de noviembre | Primera semana de noviembre; una variedad, fines de octubre (F2) | **Bien** |
| 65 plena flor | 9 de noviembre | Entre ambas | Bien |
| 69 fin de flor | 16 de noviembre | Segunda a tercera semana de noviembre (F2) | **Bien** |
| 81 inicio de color | 21 de diciembre | La cosecha ya empezó a esa fecha | **Tarde** |
| 87 cosecha principal | 4 de enero | Cosecha del 16 de diciembre al 10 de enero (F3) | **Tarde** |
| 89 | 25 de enero | La cosecha termina a fines de enero (F2, F4) | **Tarde** |
| 95 caída de hojas | 12 de abril | Marzo a abril; Heritage, fines de abril a mayo (F2) | Bien |

**Propuesta para la maduración** (supuesto, a partir de F2, F3 y F4):

| Estado | Fecha propuesta |
|---|---|
| 81 inicio de color | 7 de diciembre |
| 89 primeros frutos maduros | 14 de diciembre |
| 891 | 18 de diciembre |
| 895 | 2 de enero |
| 899 | 25 de enero |

Lo apoya otro dato: el fruto demora **30 a 35 días** desde la polinización (F7). Con plena flor el 9 de noviembre, los
primeros frutos maduran a mediados de diciembre.

El problema de la semana 1, explicado en el [`README.md`](README.md), también afecta a este cultivo.

### Caña del año en remontantes: hoy no existe en la app

| Estado | Fecha en Vilcún | Fuente |
|---|---|---|
| Inicio de la segunda floración | Tercera semana de enero | F2 |
| Fin de la segunda floración | Tercera semana de marzo | F2 |
| Cosecha al aire libre | Febrero o marzo hasta mediados de abril | F2, F3, F4 |
| Cosecha con cubierta | Hasta mayo, al menos en un ensayo | F3 |

- La fecha cambia con la zona: en Chol-Chol la segunda cosecha empezó los primeros días de febrero y en Vilcún a mediados
  (F4).
- **Cortar brotes en primavera atrasa la segunda cosecha** 5 días si se hace en noviembre y 7 si se hace en diciembre. Pero
  la producción total baja 17 % de promedio en noviembre y 40 % en diciembre (F10). La app debería guardar esa labor.
- La lluvia de otoño corta la temporada (F4).

## 4. Días grado

- **Base de 5 °C, sin tope.** Así lo usó un estudio de 1989 en frambuesas remontantes; otro, de 1979, usó 6 °C para la
  maduración. Se conocen porque un trabajo posterior los cita (F1); no se abrieron los originales.
- Un modelo para muchas especies de *Rubus* dio 6 °C como mejor base hasta la floración, con 25 °C como óptimo (F11). La
  diferencia con 5 °C es chica: no justifica cambiar y perder la comparación con temporadas anteriores.
- **Limitación:** en moras, dos años de datos no bastaron para predecir la flor ni la cosecha con días grado (F1). La
  app debe mostrar el pronóstico como rango.
- **Por tipo de caña:** los días grado de la segunda floración no se pueden mezclar con los de la primera. Hay que guardar
  un valor para cada una (supuesto).
- **Falta:** valores publicados por estado. Los registros propios de la app son hoy la mejor fuente.

## 5. Heladas, frío y calor

| Estado | Código | Temperatura de daño | Fuente | Confianza |
|---|---|---|---|---|
| Flor abierta | 60 a 67 | Entre −1,1 y 0 °C | F12 | Media |
| Flores y brotes en crecimiento | 10 a 69 | Cerca de −2,2 °C mueren | F7 | Alta |
| Cañas en reposo | 00 | −18 a −23 °C con viento seco | F7 | Alta: no ocurre en la zona |

- **Aviso propuesto:** 0 °C desde el 60 hasta el 71, y −1 °C desde el 07 hasta el 59 (supuesto, con margen).
- Una tabla de Michigan, vista solo en resumen, da −3,9 °C en botón cerrado, −1,7 °C en flor y −2,8 °C en fruto verde. Es
  menos estricta en flor; conviene la más prudente.
- **Señal de daño:** el centro de la flor se pone negro (F12). La app ya tiene la ficha «Daño por helada»: sumarle este
  dato.
- **Frío de invierno:** 800 a 1.400 horas a 7 °C o menos, según la variedad (F7). Con poco frío, Meeker brota mal (F7).
- **Punta de la caña:** pierde antes la resistencia al frío y se hiela primero (F7).
- **Lluvia y frío en flor** dan frutos chicos o que se desarman, porque se forman menos granitos (drupéolos). Hacen falta
  unos 75 a 85 de los 100 a 125 posibles para un fruto normal (F7). **Ese porcentaje no es la cuaja.**

## 6. Variedades

### Las de la app con nombre público

| Variedad | Cosechas | Peso del fruto | Época | Frío | Fuente |
|---|---|---|---|---|---|
| Meeker | Una | 2,2 g en Chile; 2,8 a 3,6 g en Washington | Mitad de la cosecha 2 a 5 días después de Cascade Harvest | Más de 1.300 horas | F5, F13 |
| Cascade Harvest | Una | 3,7 a 4,0 g | Mitad de la cosecha 2 a 5 días antes que Meeker | Falta | F13 |
| Wakefield | Una | 4,0 g (3 a 5) | Nueva Zelanda: parte el 18 de diciembre, mitad el 5 de enero, fin el 23 de enero | Medio a alto | F14 |
| Lagorai | Se maneja como una | 6,8 g según la patente; 5,7 g según el vivero | Mediados de verano | Medio a alto; el vivero dice 600 a 700 horas | F15 |
| Regina | Falta | Falta | Falta | Falta | No se encontró ninguna fuente |

- «Lagorai» se tomó como **Lagorai Plus**, el nombre de la patente (supuesto). El peso de la
  patente se leyó en ella; el del vivero, solo en resumen. Ambos son de quien la vende: confianza baja.
- Lagorai Plus da algo de fruta en la caña del año, pero muy poca (F15).
- El peso de Wakefield también es de su patente. Un ensayo de Oregón, visto en resumen, da cerca de 2,1 g para Wakefield y
  Meeker: **pesar los propios**.
- Los pesos de Washington son de cosecha a mano en parcelas chicas (F13).
- Las variedades con nombre «Código» son internas y no se buscaron.

### Remontantes que conviene sumar

| Variedad | Peso en la primera cosecha | Peso en la segunda | Fuente |
|---|---|---|---|
| Heritage | 2,0 a 2,4 g, sin separar cosechas | — | F2, F4, F5 |
| Santa Clara | 3,4 g | 4,5 g | F3 |
| Santa Catalina | 3,8 g | 4,5 g | F3 |
| Santa Teresa | 3,6 g | 5,5 g | F3 |
| Santa Guillermina (amarilla) | 4,0 g | Falta | F3 |
| Santa Isabel | 4,6 g | Falta | F3 |
| Santa Eduvina | 4,6 g | Falta | F3 |
| Santa Rosa (sin espinas) | Intermedio | Falta | F3 |

**El mismo cultivar pesa hasta 50 % más en la segunda cosecha.** El peso debe guardarse por variedad **y por cosecha**.

**Santa Guillermina madura amarilla:** la app no debe leer su color como fruta verde. Es el mismo cuidado que con la
frutilla blanca.

## 7. Mediciones

| Medición | Cómo | Cuándo | Fuente |
|---|---|---|---|
| Cañas por metro de hilera | Contar después de la poda | 00 | F5 |
| Yemas por caña y porcentaje que brota | Contar nudos y laterales en 10 cañas | 00 y 15 | F7 |
| Laterales por caña | En las mismas cañas | 51 a 65 | F5, F7 |
| Flores y frutos por lateral | En laterales de abajo, del medio y de arriba | 60 a 79 | F7 |
| Peso del fruto | 25 frutos por cosecha y variedad | 89 a 899 | F13 |
| Avance de cosecha | Kilos acumulados sobre el total | 891 a 899 | Supuesto |

Contar arriba, al medio y abajo importa: la posición del lateral cambia cuántos frutos da, y los de la punta abren antes (F7).

## 8. Rendimiento

**Toneladas por hectárea = (10.000 ÷ distancia entre hileras en m) × cañas por metro × laterales por caña × frutos por
lateral × peso del fruto (g) ÷ 1.000.000**

La fórmula sigue los componentes que nombran INIA y las universidades de Oregón y Washington (F5, F7). Ejemplo **supuesto**:
hileras a 3 m, 12 cañas, 8 laterales, 10 frutos y 3 g dan 9,6 t/ha, cerca de la meta de INIA.

| Componente | Valor | Fuente | Confianza |
|---|---|---|---|
| Plantas por hectárea | 6.667 a 11.111 | F5 | Alta |
| Cañas por metro | 10 a 15 después de la poda | F5 | Alta |
| Yemas por caña | Al menos 15 al rebajar una remontante | F5 | Alta |
| Yemas que brotan, Meeker | 40 a 59 % | F7 | Alta |
| Flores por lateral, Meeker | 9 a 16 | F7 | Alta |
| **Cuaja** | **Falta** | — | — |
| Peso del fruto | 2,5 a 5 g como meta | F5 | Alta |
| Meta de rendimiento | 10 a 12 t/ha | F5 | Alta |

- **Más cañas no significa más fruta** (F5): sobre 15 por metro conviene avisar.
- **La planta compensa:** si se pierden laterales, los otros dan más (F7). Un cálculo hecho temprano no debe tomarse como
  definitivo.
- **En remontantes se hacen dos cálculos**, uno por tipo de caña. En Vilcún la segunda cosecha dio 70 a 80 % del total (F16).
  En los años 80 el reparto cambió mucho según el lugar y la edad: al tercer año, 54 y 46 % en Vilcún, y 22 y 78 % en
  Chol-Chol (F4).
- La app calcula «frutos por planta × plantas». Sirve si la foto toma la planta entera; con cañas en hilera corrida, por metro
  es más fácil de comprobar (supuesto).

### Rendimientos medidos en Chile

| Variedad y lugar | t/ha | Fuente |
|---|---|---|
| Heritage, Vilcún, años 90 | 8,0 | F2 |
| Chilcotin, de una cosecha, Vilcún, años 90 | 11,0 | F2 |
| Tres remontantes, Vilcún, 1981-84 | 9,6 a 10,4 | F4 |
| Las mismas en Chol-Chol | 2,7 a 3,7 | F4 |
| Siete variedades Santas, Vilcún, 2024-25, con cubierta en la segunda cosecha | 11,2 a 15,1 | F16 |

## 9. Plagas y enfermedades

La app nunca recomienda productos: muestra qué mirar y cuándo conviene pedir ayuda. Con 90 fichas, este es el cultivo más
completo.

### Umbrales de INIA que la app puede mostrar (F5)

| Plaga | Cómo se revisa | Planta en producción | Planta de 0 a 1 año |
|---|---|---|---|
| Gusanos blancos | 20 cubos de suelo de 20 cm, fines de verano a otoño | Más de 10 larvas/m² | Más de 1 larva/m² |
| Cuncunillas negras | Igual, de mayo a julio | Más de 10 larvas/m² | Más de 5 larvas/m² |
| Burritos *Otiorhynchus* | Suelo en otoño; adultos en 100 plantas | Con solo encontrarlos | Con solo encontrarlos |
| Burritos *Naupactus*, adultos | Sacudir 100 plantas sobre un paño | Más de 10 cada 100 m de hilera | Con solo encontrarlos |
| Cabrito (*Aegorhinus superciliosus*) | Mirar brotes; raíces de 30 plantas | Con solo encontrarlo | Con solo encontrarlo |
| Pololos, adultos | De noche, golpear ramas sobre una lona | Más de 5 por metro de hilera | Con solo encontrarlos |
| Arañitas | 50 hojas por semana, con lupa | Más de 3 por hoja | Con solo encontrarlas |
| Pulgones | 100 ramilletes por hectárea, antes de la flor | Más de 10 % de brotes | — |
| Chanchitos blancos | 20 trampas de cartón por cuartel | Con solo encontrarlos | Con solo encontrarlos |
| *Proeulia* | 100 brotes por cuartel | Más de 1 % de brotes o frutos | — |
| *Lobesia botrana* | Trampas | **Control obligatorio: contactar al SAG** | Igual |

Confianza alta para *mostrar* el límite, media para decidir solo con él. Un cubo de 20 cm representa 0,04 m²: 20 cubos son 0,8
m², así que 10 larvas/m² equivalen a **8 larvas en total**. La app puede hacer esa cuenta.

### Fichas que faltan o conviene ampliar

| Nombre | Qué se ve | Fuente | Prioridad |
|---|---|---|---|
| Roya tardía (*Pucciniastrum americanum*) | Puntos amarillos bajo las hojas; daña la fruta de remontantes a fines de verano | F17 | Alta: la app solo tiene la otra roya |
| Cuncunillas negras (Hepialidae) | Larvas en el suelo | F5, F18 | Media |
| Avispa barrenadora de los brotes (*Ametastegia glabrata*) | Hoyos en yemas y cañas, de fines de verano a otoño; se cría en romaza, duraznillo y vinagrillo | F18 | Media |
| Langostino de la frambuesa | Falta describirlo | F18 | Baja |
| Gusano de los penachos | Larvas con mechones; huevos pegados a las ramas en invierno | F5, F18 | Baja |
| Conchuela de la rosa | En la parte baja de la caña | F18 | Baja |
| Tijereta | Revisar con trampas desde fines de agosto | F18 | Baja |

- *Lobesia botrana* ya se pidió en [arándano](arandano.md) y [vid](vid.md).
- **Botritis:** en un ensayo con Heritage en Linares, **todos los estados desde flor hasta fruto de 10 mm** fueron
  susceptibles (F19). El aviso por lluvia debe ir del 60 al 79, no solo en flor.
- **Fechas de la botritis en remontantes:** hay dos períodos de riesgo, uno por floración.

## 10. Contradicciones, lo que falta y qué programar

### Las fuentes no coinciden

- **Peso de Meeker:** 2,2 g (F5) o 2,8 a 3,6 g (F13). Otro clima y cosecha a mano: usar 2,2 a 2,8 en Chile y pesar.
- **Cañas por metro:** 10 a 12 en el manual de 2013 (F20) y 10 a 15 en el de 2017 (F5). Usar el más nuevo.
- **Cuncunillas negras:** el manual de 2013 dice más de 20 larvas/m² (F18) y el de 2017, más de 10 (F5). Usar 10.
- **Vocabulario:** un informativo de INIA llama «primocañas» a la primera cosecha en sus tablas y «floricañas» en su texto
  (F16). La primera cosecha viene de la **caña de dos años** (F3).
- **Superficie:** 2.063 ha en el catastro de 2022 (F6) y 7.550 en el censo de 2007, citado por INIA (F21). El catastro no
  cuenta los huertos chicos.

### Falta

- Cuaja medida, en cualquier variedad.
- Algún dato público de Regina.
- Días grado publicados por estado.
- Un artículo de 2025 con flores y laterales de Meeker y Willamette, que no se abrió.

### Para medir en terreno

1. **Cuaja:** marcar 10 laterales por variedad, contar flores en 65 y frutos tres semanas después.
2. **Peso:** 25 frutos por variedad en cada cosecha.
3. **Laterales:** contar los de 10 cañas por variedad. Con eso se completa la fórmula.

### Qué cambio toca registros ya guardados

| Cambio | ¿Afecta lo guardado? | Qué hacer |
|---|---|---|
| Texto del 65 | No cambia el código. Pero quien leyó «final» pudo usarlo tarde | Avisar una vez; no convertir |
| Dejar de ofrecer el 08 y corregir el 09 | Sí. Un 08 guardado equivale al 09 original. Un 09 guardado en laterales pudo ser «orejas de ratón», algo más avanzado | **No convertir solos.** La diferencia es de un paso; al comparar con otros estudios, leer 08 como 09 |
| Dejar de ofrecer 82 y 83 | Sí, los que ya existen | Conservarlos; en gráficos, tratarlos como fruta previa al 81 |
| Dejar de ofrecer el 87 | Sí, los que ya existen | Conservarlos y mostrarlos. **No convertir solos:** pudo ser cualquier punto de la cosecha |
| Aclarar los centímetros de 31 a 38 | No cambia el código. Lo guardado pudo medirse en cm | Dejar una nota en el informe |
| Campo «tipo de caña» | Los antiguos no lo tienen | Dejarlos «sin indicar»; no adivinar |
| Peso por variedad | **Sí: las estimaciones viejas darían otro resultado** | Aplicar solo a las nuevas, o guardar el peso usado |
| Calendario de maduración | No cambia registros, pero sí la sugerencia automática | Comparar antes con fotos ya anotadas |
| Base térmica y 1 de septiembre | — | **No tocar** |

### Para programar, por orden

1. Textos de 65, 09 y 69; dejar de ofrecer 08, 82, 83 y 87; citar la escala correcta.
2. Peso por variedad, y por cosecha en remontantes.
3. Calendario de maduración adelantado.
4. Tipo de variedad (una o dos cosechas) y tipo de caña en cada observación.
5. Segundo calendario y segundos días grado, para la caña del año.
6. Rendimiento por metro de hilera, con laterales y frutos.
7. Avisos de helada y umbrales de INIA.
8. Roya tardía y las demás fichas.

## 11. Fuentes

Consultadas el 2026-12-29.

| N.º | Autor, año y título | Enlace | ¿Se abrió? | Zona |
|---|---|---|---|---|
| F1 | Vance y otros, 2019. Fruit development in blackberry types and cultivars (cita los estudios de frambuesa) | [PDF](https://journal.americanpomological.org/index.php/jofaps/article/download/3036/3040/6431) | En parte | Oregón |
| F2 | Torres, 2003. Antecedentes de variedades de frambuesas en el sur de Chile. INIA Raihuén, Informativo 4 | [PDF](https://biblioteca.inia.cl/server/api/core/bitstreams/f754c426-f204-41ac-9f85-b84e2955d582/content) | Sí | Vilcún, La Araucanía |
| F3 | Romero, González y Cabrera, 2025. Calidad en variedades al aire libre en Vilcún. INIA Carillanca, Informativo 241 | [PDF](https://biblioteca.inia.cl/server/api/core/bitstreams/5cc71ce5-8525-409c-9cca-d95bf716505a/content) | Sí | Vilcún |
| F4 | Godoy, 1986. Tres variedades remontantes en dos localidades de la IX Región. IPA Carillanca | [PDF](https://biblioteca.inia.cl/server/api/core/bitstreams/1b5b6f03-2a2d-47e0-97bb-9d9dee019f04/content) | Sí | Vilcún y Chol-Chol |
| F5 | Morales (ed.), 2017. Manual de manejo agronómico del frambueso. INIA, Boletín 372 | [PDF](https://biblioteca.inia.cl/server/api/core/bitstreams/1237ffdb-2623-4b6f-ae8b-beccafc46e1d/content) | Sí | Centro-sur de Chile |
| F6 | Ciren y Odepa, 2024. Catastro frutícola de O'Higgins, resumen nacional | [PDF](https://bibliotecadigital.ciren.cl/server/api/core/bitstreams/40c69762-201b-4eb5-8732-f663d12b45c1/content) | Sí | Chile |
| F7 | Universidades de Oregón, Washington y Idaho, 2007. Commercial red raspberry production, PNW 598 | [PDF](https://s3.wp.wsu.edu/uploads/sites/2056/2023/05/Commerical-Red-Raspberry-Production.pdf) | Sí | Noroeste de Estados Unidos |
| F8 | Schmid, Höhn, Graf y Höpli, 2001. Phenological growth stages of raspberry. Agrarforschung | [Página](https://www.agrarforschungschweiz.ch/en/2001/05/phenological-growth-stages-of-raspberry-rubus-idaeus-l) | Sí (el PDF lo entregó la persona usuaria) | Suiza |
| F9 | Meier (ed.), 2001. Monografía BBCH: escala general | [PDF](https://www.masaf.gov.it/flex/AppData/WebLive/Agrometeo/MIEPFY800/BBCHengl2001.pdf) | Sí | General |
| F10 | González y otros, 2025. Poda de brotes en primavera en frambuesa tipo Santas. INIA Carillanca, Informativo 254 | [PDF](https://biblioteca.inia.cl/server/api/core/bitstreams/ce81d813-c2c7-4659-a059-215c5d6ad9b8/content) | Sí | Vilcún |
| F11 | Black y otros, 2008. A heat unit model for predicting bloom dates in *Rubus* | [Resumen](https://digitalcommons.usu.edu/psc_facpub/477) | Solo resumen | Estados Unidos |
| F12 | Demchak. Frost and freeze damage on berry crops. Universidad Estatal de Pensilvania | [Página](https://extension.psu.edu/frost-and-freeze-damage-on-berry-crops) | Sí | Estados Unidos |
| F13 | Moore y otros, 2015. 'Cascade Harvest' red raspberry. HortScience 50 | [PDF](https://s3.wp.wsu.edu/uploads/sites/1032/2015/10/Moore-et-al.-2015-%E2%80%98Cascade-Harvest%E2%80%99-Red-Raspberry.pdf) | Sí | Washington |
| F14 | Patente USPP21185, 'Wakefield' | [Página](https://patents.google.com/patent/USPP21185) | Sí | Nueva Zelanda |
| F15 | Patente USPP25636, 'Lagorai Plus' | [Página](https://patents.google.com/patent/USPP25636P3/en) | Sí | Norte de Italia |
| F16 | González y otros, 2025. Nuevas variedades tipo Santas en La Araucanía. INIA Carillanca, Informativo 245 | [PDF](https://biblioteca.inia.cl/server/api/core/bitstreams/511dcff8-6b38-43df-91c2-25841a7212fa/content) | Sí | Vilcún |
| F17 | INIA, 2013. Manejo de enfermedades en frambuesa. Boletín 264 | [PDF](https://biblioteca.inia.cl/server/api/core/bitstreams/8b76916d-dbf4-4741-a552-a594dfbb1f7f/content) | Sí | Chile |
| F18 | INIA, 2013. Insectos y ácaros plaga en frambuesa. Boletín 264 | [PDF](https://biblioteca.inia.cl/server/api/core/bitstreams/64bacdbf-54ad-4cff-8500-ea4e5f225757/content) | En parte | Chile |
| F19 | Torres, Álvarez y Morales, 1990. Estados fenológicos susceptibles a *Botrytis*. Agricultura Técnica 50 | [PDF](https://biblioteca.inia.cl/server/api/core/bitstreams/5b0d1953-61d8-4527-9006-387a2f570dde/content) | Sí | Linares |
| F20 | González, 2013. Conducción y poda de frambuesa. INIA, Boletín 264 | [PDF](https://biblioteca.inia.cl/server/api/core/bitstreams/02190caf-6786-4d1c-acec-6749fd8e8a65/content) | Sí | Chile |
| F21 | Morales, 2009. Principales variedades en Chile. INIA, Boletín 192 | [PDF](https://biblioteca.inia.cl/server/api/core/bitstreams/8ffbe9f7-d28a-4d2d-9521-69dc9bcc01bc/content) | Sí | Chile |
