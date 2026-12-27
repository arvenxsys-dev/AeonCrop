# Ficha: arándano alto (*Vaccinium corymbosum*)

- **Estado:** en curso. Rendimiento, variedades, heladas, sanidad y las correcciones de la escala BBCH
  se pueden programar; los días grado y el calendario necesitan más respaldo (ver sección 9).
- **Última revisión:** 2026-12-27
- **Zona a la que aplica:** Chile centro-sur, de Maule a Los Lagos.
- **Resumen:** INIA publica en Chile datos por variedad de peso de fruto, frío, plantas por hectárea y
  yemas por planta, además de umbrales de plagas y daño por helada. No se encontró una temperatura base
  validada para Chile ni fechas por variedad. El artículo de la escala BBCH se leyó sin su tabla de códigos.

Los números F1, F2… remiten a la sección 10. Confianza: **Alta**, **Media** o **Baja** (reglas en
[`PLANTILLA.md`](PLANTILLA.md)). «Supuesto» marca lo deducido aquí.

## 1. Identidad

| Campo | Valor | Fuente | Confianza |
|---|---|---|---|
| Clave | `arandano` | app | — |
| Nombre científico | *Vaccinium corymbosum* (arándano alto) e híbridos | F1 | Alta |
| Tipo | Frutal menor, arbusto perenne; en la app figura como «Frutal» | F1 | Alta |
| Hoja | Caduca; Legacy conserva hojas en invierno | F1 | Alta |
| Grupos que cambian el calendario | Alto del norte (más frío), alto del sur (menos frío), ojo de conejo | F1 | Alta |
| Superficie en Chile | 14.020 ha en 2025; eran 18.375 ha en 2020 | F7 | Alta |
| Regiones con más superficie (total 17.821 ha) | Maule 5.625 ha y Ñuble 4.142 ha; siguen La Araucanía, Los Ríos, Biobío y Los Lagos | F6 | Media |

Las dos cifras de superficie son de años distintos y no se suman ni comparan entre regiones.

## 2. Escala BBCH

La app usa 27 estados y cita a Wichura et al. (2024) (F10). Se leyó el **borrador aceptado** del
artículo: el texto está completo, pero **no trae la tabla de códigos (Tab. 1), la de equivalencias ni las
fotos**. Lo de abajo sale del texto. La escala vale para arándano alto del norte, del sur y ojo de conejo,
y se hizo con Duke, Liberty, Draper y Top Shelf en Alemania.

### Qué hay que corregir en la app

| Código | En la app | Según el artículo | Cambio | Confianza |
|---|---|---|---|---|
| 53 | No está | Tras abrirse la yema se ve el racimo apretado (53 y 55) | Agregar | Media |
| 55 | Las yemas florales se abren | Racimo apretado visible | Ajustar el texto | Media |
| 56 | No está | Los racimos se separan y los pedicelos empiezan a alargarse | Agregar | Alta |
| 57 | No está | Inflorescencia con su eje y flores aún cerradas | Agregar | Alta |
| **59** | **Separación de racimos** | **Botón rosado tardío: tamaño final, aún cerrado; de blanco a rosado oscuro** | **Corregir** | Alta |
| 60 | No está | Se abre la primera flor, la más distal del racimo | Agregar | Alta |
| 61 | Cerca del 10 % abiertas | 5 a 10 % de flores abiertas | Ajustar el texto | Alta |
| 63 | No está | Cerca del 30 % abiertas; el texto da el porcentaje, no el número 63 | Agregar | Media |
| 67 | No está | Las primeras flores se marchitan; cerca del 80 % ya abrió | Agregar | Alta |
| 78 | No está | Fruto cerca del 80 % de su tamaño, cuando pasa a rosado (junto a 81) | Agregar | Media |
| **891 a 899** | **No están** | **Parte de la fruta madura, cosechada o no; el texto nombra 891, 895 y 899** | **Agregar** | Alta |
| 91 | No está | Termina el crecimiento; ya están formadas las yemas del año siguiente | Agregar | Alta |
| 92, 95, 97 | No están | Cambio de color y caída de hojas, en avance | Agregar | Alta |

Coinciden con la app: 00, 11, 19, 25, 27, 29, 39, 51, 65, 69, 71 y 81. Sin definición en el texto, y por
eso sin comprobar: 01, 07, 09, 10, 15, 21, 32, 33, 75, 79, 85 y 89.

**Cuidado con el 59.** Los registros ya guardados como 59 quieren decir «separación de racimos», que en el
artículo es **56**. Al corregir la escala hay que pasarlos a 56, o quedarán como botón rosado. La app ya
sabe convertir códigos (`BBCH_RENAMED`), pero en arándano esa lista está vacía. Hay que separarlos de los
59 nuevos, que se anotarán con el significado correcto.

### Reglas de uso que da el artículo

- **891 a 899** cuentan la fruta madura en total, esté en la planta o cosechada. No son números de pasada.
  La idea viene de la escala de frambuesa (Schmid et al., 2001), igual que en la app. Que 891 sea 10 % y
  895 sea 50 % es un **supuesto**, tomado de frambuesa.
- Los estados **6, 7 y parte del 8 ocurren a la vez**. Un fruto se pone rosado con cerca del 80 % de su
  tamaño: 81 puede llegar **antes** que 79. La app no debe tratarlo como error ni retroceso.
- Un cuartel desparejo se anota con tres valores: 61-65-69 es principal 65, con rango de 61 a 69.
- Tras la cosecha puede haber otra brotación, que repite 10 a 19. Tampoco es un retroceso.
- **Legacy no bota todas las hojas**: llega a 97 aunque conserve follaje.
- 67 llega unos 10 a 12 días después de iniciada la flor, según variedad y temperatura (Alemania).
- Si 55 y 56 no se distinguen, se anota el mayor.
- Colmenas desde 60.

### Equivalencia con los estados que usa INIA

INIA registra en Maule una secuencia adaptada de Schilder et al. (2004) (F3). Los nombres son de F3; la
columna BBCH es un **supuesto** de esta ficha. El artículo trae una equivalencia parecida, pero en una de
las tablas que faltan.

| Estado en INIA | BBCH |
|---|---|
| Yema cerrada | 00 |
| Yema hinchada | 51 |
| Quiebre de yema | 53 |
| Racimo apretado | 55 |
| Punta verde temprana y tardía | 07 y 09 |
| Brotes en expansión | 15 |
| Botón rosado temprano | 57 |
| Botón rosado tardío | 59 |
| Inicio de floración | 61 |
| Plena floración | 65 |
| Caída de pétalos | 67 a 69 |
| Fruto verde | 71 a 78 |
| Pinta | 81 |
| 25 % y 75 % de cobertura azul | entre 81 y 89 |

### Hitos para informes y pronóstico

**51** hinchazón de yemas florales, **61** inicio de flor, **65** plena flor, **71** cuaja, **81** inicio
de color y **891** primera fruta madura.

El 891 que ya usa la app **es correcto para arándano**. No se marca porque a la escala de la app le falta
ese código: la solución es agregarlo, no cambiar el hito. Sí hay que cambiar el nombre de 51, que en
arándano no es «botón floral visible».

## 3. Calendario esperado

No hay una tabla por variedad y zona. Estas son las fechas encontradas:

| Etapa | Fecha | Dónde y cuándo | Fuente | Confianza |
|---|---|---|---|---|
| Inicio de flor a plena flor | octubre | Vilcún, La Araucanía, 2012 | F2 | Media |
| Brotación a floración | 1 al 30 de octubre | Huerto de Brigitta, sur, 2012 | F2 | Media |
| Entre cuaja y llenado de fruto | 22 de noviembre | Vilcún, La Araucanía, 2012 | F2 | Media |
| Crecimiento de fruto | 1 de noviembre al 7 de enero | Huerto de Brigitta, sur, 2012-13 | F2 | Media |
| Cosecha | 10 de enero al 15 de febrero | Huerto de Brigitta, sur, 2013 | F2 | Media |
| Cosecha temprana en la zona sur | fines de diciembre a inicio de enero | Zona sur | F2 | Media |
| Cosecha tardía en la zona sur | fines de febrero a segunda quincena de marzo | Zona sur | F2 | Media |
| Cosecha en el país | noviembre a marzo | Chile | F2 | Alta |
| Floración: entrada de colmenas | desde septiembre, según variedad | Chile | F1 | Media |

**Orden entre variedades** (F1, F4; confianza alta): Legacy florece temprano y por más tiempo; Duke
florece tarde pero concentrado y se cosecha semitemprano; Brigitta y Legacy son intermedias; Elliott es
tardía.

**Bajo túnel** (macetas, Maule): yema hinchada la primera semana de agosto, cuaja la primera de octubre y
fruta madura desde la cuarta de noviembre (F3). No sirve para huertos al aire libre: el propio estudio
mide 15 a 20 días de adelanto solo en la salida del receso.

### Comparación con el calendario de la app

La tabla de la app (`EXPECTED_BLUE`, semana 1 = 7 de septiembre) pone inicio de flor el 21 de septiembre,
plena flor el 5 de octubre, cuaja el 2 de noviembre y fruta madura el 18 de enero. Frente a La Araucanía:

- La floración de la app parece **adelantada**: allá transcurrió durante octubre.
- Cuaja y cosecha calzan bien con el huerto de Brigitta.

Son datos de **una sola temporada** y pocos lugares. No alcanzan para cambiar la tabla; sí para tratarla
como provisional y separar, más adelante, Maule-Ñuble de La Araucanía-Los Lagos.

## 4. Días grado, frío y heladas

| Dato | Valor | Fuente | Confianza |
|---|---|---|---|
| Temperatura base validada para Chile | **falta** | — | — |
| Base usada en estudios de INIA en el sur | 10 °C | F11 | Baja |
| Base citada para arándano alto en EE. UU. y Argentina | 7 °C (rango 7 a 8 °C) | F11 | Baja |
| Base que usa hoy la app | 5 °C, heredada de frambuesa | app | Sin respaldo |
| Días grado entre estados | **falta** | — | — |
| Temperatura óptima de brotes, hojas y frutos | 20 a 26 °C | F1 | Alta |
| Temperatura óptima de raíces | 18 a 22 °C | F1 | Alta |
| Daño por calor en fruta | sobre 29 °C | F2 | Alta |

**Propuesta:** probar 7 °C como base provisional, por ser la citada para desarrollo de la planta. La de
10 °C aparece en comparaciones de rendimiento entre zonas. Es un **supuesto**: conviene decidirlo con los
registros propios de la app, eligiendo la base que dé totales más parejos entre temporadas.

### Frío invernal

El rango del cultivo va de 400 a 1.200 horas bajo 7 °C (F1). Por variedad, ver la sección 5.

### Temperaturas de daño por helada

| Estado | BBCH aprox. (supuesto) | INIA, sur de Chile (F2) | Univ. de Michigan (F9, no leída) |
|---|---|---|---|
| Yema hinchada | 51 | −6 °C | −12 a −9 °C |
| Racimo apretado | 55 | falta | −7 a −5 °C |
| Botón floral | 57 a 59 | −4 °C | −5 a −3 °C (botón rosado) |
| Plena flor | 65 | −2,3 °C | −2 °C |
| Cuaja o caída de pétalos | 71 | −1,1 °C | 0 °C |

- Confianza: Media para INIA, que los da como promedios entre especies; Baja para Michigan.
- **Contradicción:** otra publicación de INIA (F5) pone el daño en flor bajo **−0,6 °C**, más estricto.
- Para una alerta conviene avisar en **0 °C** desde plena flor (65), que cubre las tres fuentes.

### Lluvia y otras condiciones

| Condición | Efecto | Fuente | Confianza |
|---|---|---|---|
| Más de 60 mm en plena flor | Rendimiento 20 a 40 % menor | F4 | Media |
| Más de 5 mm en cosecha | Afecta la calidad de la fruta en la zona sur | F2 | Media |
| Follaje mojado más de 12 a 14 horas y sobre 12 °C | Riesgo de botritis en fruta | F1 | Alta |
| Menos de 12 °C en floración | Las abejas trabajan mal | F1 | Alta |

## 5. Variedades

En cursiva, las que hoy no están en la app; su código es una propuesta.

| Variedad | Código | Época | Frío (horas bajo 7 °C) | Peso de fruto (g) | Notas | Fuente | Confianza |
|---|---|---|---|---|---|---|---|
| Duke | DUK | Semitemprana | 700 a 900 | 1,7 | Fruta firme; tiende a sobrecargar | F1, F5 | Alta |
| Legacy | LEG | Intermedia | 500 a 600 (F1); 500 a 700 (F5) | 2,0 | Seis o más cosechas; floración larga | F1, F4, F5 | Alta |
| Brigitta | BRI | Intermedia | 700 a 900 (F1); 800 a 900 (F5) | 1,8 | Sufre con el calor; sensible a plateado | F1, F5 | Alta |
| Emerald | EME | falta | 250 | 2,2 (Florida, F15) | Bajo frío; floración larga | F1 | Media; peso, Baja |
| Ventura | VEN | Temprana | 300 a 500 | 2 | Bajo frío; cosecha de 4 a 6 semanas | F8, F1 | Media |
| *Elliott* | ELL | Tardía | 800 a 1.200 (F1); 900 a 1.200 (F5) | 1,5 | De Temuco al sur; en retirada | F1, F2, F5 | Alta |
| *Bluecrop* | BLC | falta | 800 a 1.000 | falta | Tiende a sobrecargar | F5, F2 | Alta |
| *Aurora* | AUR | Tardía | 800 a 900 | falta | | F5, F1 | Media |
| *Liberty* | LIB | Tardía | 800 | falta | | F5, F1 | Media |
| *Draper* | DRA | falta | falta | falta | Madura junta: más del 60 % en la primera cosecha | F2 | Media |
| *Blue Ribbon* | BRB | Temprana a media | medio | falta | Calibre de 18 mm; cosecha extendida | F1, F4 | Media |
| *Top Shelf* | TSH | Media | medio | falta | Dos cosechas concentradas | F1 | Media |
| *Cargo* | CAR | Media a tardía | medio | falta | Calibre promedio de 15,8 mm | F1 | Media |

**Sugerencia:** agregar primero Elliott, Bluecrop, Draper, Liberty y Aurora, evaluadas por INIA en el sur.
Emerald y Ventura son de bajo frío y calzan más con zonas cálidas. Los usuarios que ya las usan no deben
perderlas.

## 6. Mediciones

Hoy la app ofrece por planta cañas, primocañas y laterales, que son de frambuesa. Para arándano:

| Medición | Unidad | Cómo se toma | Cuándo | Rango de referencia | Fuente | Confianza |
|---|---|---|---|---|---|---|
| Yemas florales por planta | n.º | Contar antes y después de podar | Receso | 313 a 542 según variedad (sección 7) | F1 | Alta |
| Yemas florales por ramilla | n.º | Contar en ramillas de más de 20 cm | Receso | 6 como mínimo; 12 a 14 al despuntar | F1, F12 | Alta |
| Largo de ramilla | cm | Desde la base | Receso | «Palito» < 5; ramilla 5 a 25; rama > 25 | F12, F13 | Alta |
| Flores por yema | n.º | Contar el racimo | Floración | 8 en yema simple, 12 en doble | F13 | Media |
| Avance de cosecha | % | Fruta madura o cosechada sobre el total | 891 a 899 | 0 a 100 | F10 | Alta |
| Cuaja | % | Frutos ÷ flores en racimos marcados | 65 a 75 | falta por variedad | — | — |
| Peso de fruto | g | Promedio de una muestra | Cosecha | 1,5 a 2,0 | F1 | Alta |
| Calibre | mm | Pie de metro o calibrador | Cosecha | Pequeño ≤ 10; medio 11 a 15; grande ≥ 16 | F4 | Alta |
| Cobertura azul | % | A simple vista | 81 a 89 | Cosechar con azul uniforme | F1, F3 | Alta |
| Firmeza | gf/mm | Equipo | Cosecha | 173 en Blue Ribbon | F4 | Media |
| Sólidos solubles | °Brix | Refractómetro | Cosecha | 11,8 (Blue Ribbon) a 12,1 (Brigitta) | F4, F2 | Media |

## 7. Rendimiento

INIA estima la carga **desde la yema**, antes de la floración (F1):

```text
yemas por planta = rendimiento esperado (kg/ha) ÷ (plantas/ha × frutos por yema × peso del fruto en kg) ÷ 0,8
plantas/ha       = (100 ÷ distancia entre hileras) × (100 ÷ distancia sobre hilera) × fracción de plantas vivas
```

El 0,8 es un resguardo del 20 %, **no** el porcentaje de cuaja. Se usan 6 frutos por yema.

Al revés, sirve para que la app pronostique en invierno:

```text
kg por planta = yemas por planta × frutos por yema × peso del fruto (g) ÷ 1000 × 0,8
```

Valores de INIA para 12.500 kg/ha, plantas de 6 años y 2 % de plantas muertas:

| Dato | Legacy | Brigitta | Elliott | Duke |
|---|---|---|---|---|
| Plantas por hectárea | 4.083 | 3.267 | 3.267 | 3.063 |
| Yemas por planta | 313 | 433 | 542 | 506 |
| Frutos por yema | 6 | 6 | 6 | 6 |
| Peso del fruto (g) | 2,0 | 1,8 | 1,5 | 1,7 |

Al rehacer la cuenta dan 319, 443, 531 y 500 yemas: diferencias menores al 3 %, atribuibles a redondeo.
Las 3.063 plantas de Duke no cuadran con el marco de 1 × 3 m, que da 3.267.

| Otro dato | Valor | Fuente | Confianza |
|---|---|---|---|
| Marco de plantación | 3 m entre hileras; 0,8 a 1 m sobre la hilera | F1, F5 | Alta |
| Cuaja por variedad | **falta**; 60 % en Valle Central y 62 % en Secano Interior, 2015 | F11 | Baja |
| Rendimiento esperado de referencia | 12,5 t/ha | F1 | Alta |
| Promedio de 45 productores del sur, año con heladas | 6 t/ha (2012-13) | F2 | Media |
| Rendimiento alto | 18 a 20 t/ha en Legacy; hasta 20 en Brigitta | F1 | Media |
| Potencial | puede superar 30 t/ha | F1 | Media |
| Días entre cosechas, fruta blanda (Legacy, Brigitta) | 3 a 5 | F1, F2 | Alta |
| Días entre cosechas, fruta firme (Duke) | hasta 7 (F1); 7 a 10 (F2) | F1, F2 | Media |

**Qué cambiar en la app**

- Peso por defecto: 1,8 g es correcto para Brigitta, pero conviene uno **por variedad**.
- Cuaja por defecto: el 80 % parece alto frente al 60 a 62 % encontrado. Falta confirmarlo.
- Agregar el pronóstico desde yemas, que hoy no existe.

**Estructuras en la foto:** las que ya tiene la app sirven (yema, brote, yema floral, racimo, flor, flor
pasada y fruto verde, rosado y azul). En el cálculo, «yema floral» y «racimo» se suman como **una flor**
cada uno, pero son varias: habría que multiplicarlos por las flores de cada yema.

## 8. Plagas, enfermedades y malezas

La app tiene 89 fichas aplicables. **Faltan estas siete**, todas citadas por INIA para arándano (F1):

| Nombre | Nombre científico | Tipo | Cómo se reconoce |
|---|---|---|---|
| Plateado | *Chondrostereum purpureum* | Enfermedad | Hojas de color plomizo; interior de la madera necrosado |
| Armilariosis | *Armillaria mellea* | Enfermedad | Micelio en el cuello de la planta |
| Verticilosis | *Verticillium dahliae* | Enfermedad | Marchitez y bordes de hoja secos en verano; anillos oscuros al cortar el tallo |
| Polilla de la vid | *Lobesia botrana* | Plaga cuarentenaria | Trampas de feromona y daño en fruto |
| Cuncunillas negras | falta | Plaga | Larvas en el suelo, de fines de mayo a inicios de julio |
| Gusano de los penachos | *Orgyia antiqua* (nombre en F14) | Plaga | Masas de huevos pegadas a ramas en invierno |
| Capachito de los frutales | *Naupactus cervinus* | Plaga | Adulto gris parduzco de 7 a 9 mm con franja lateral blanca (F14) |

La app llama a *Aegorhinus nodipennis* «Burrito de la frambuesa»; INIA lo trata como **cabrito** (F1).

### Umbrales de monitoreo

Plantas en producción. En plantas de 0 a 1 año el umbral es cero, salvo gusanos blancos (1 larva/m²).
Fuente F1, confianza alta. Un umbral indica cuándo actuar; el manejo lo define quien asesora el huerto.

| Plaga | Muestra | Época | Umbral |
|---|---|---|---|
| Gusanos blancos | 20 cubos de suelo de 20 × 20 × 30 cm por sector | Fin de verano y otoño | > 10 larvas/m² |
| Cuncunillas negras | 10 a 20 cubos de 20 × 20 × 10 cm por cuartel | Fines de mayo a inicios de julio | > 10 larvas/m² |
| Burritos *Otiorhynchus*, larvas | 10 cubos de 20 × 20 × 20 cm por sector | Otoño y agosto | Presencia |
| Burritos *Otiorhynchus*, adultos | 30 plantas por cuartel | Desde mediados de octubre | Presencia |
| Burritos *Naupactus*, larvas | 10 cubos de 20 × 20 × 30 cm por sector | Otoño y agosto | > 5 por planta (*N. xanthographus*) |
| Burritos *Naupactus*, adultos | 30 plantas por cuartel | Primavera y verano | > 10 adultos en 100 plantas |
| Cabritos, larvas | Cuello y raíces de 30 plantas por sector | Receso | Presencia |
| Cabritos, adultos | Follaje de plantas del borde | Primavera y verano | Presencia |
| Pololos *Sericoides* | Follaje de cada cuartel | Crecimiento de fruto | > 5 adultos por metro lineal |
| Chanchitos blancos | 20 trampas de cartón corrugado por cuartel | Cuaja | Presencia |
| *Proeulia* | 100 brotes por cuartel | Desde inicio de primavera | > 1 % de brotes o frutos con daño |
| *Lobesia botrana* | Trampas de feromona | Crecimiento de fruto | Presencia (control oficial) |

Sobre *Drosophila suzukii* en arándano en Chile no se encontró una fuente específica.

## 9. Contradicciones y lo que falta

**Contradicciones**

- Helada en flor: −2,3 °C (F2) o −0,6 °C (F5). Usar 0 °C como aviso.
- Peso del fruto de Duke: 1,7 g en la tabla y 1,6 en el texto de F1, que además escribe «16 g» por un
  error de decimales. Se usa 1,7.
- Flores por yema: 8 en simple y 12 en doble (F13); 5 a 10 (F2); 7 a 12 (F10); 6 frutos útiles (F1). No se excluyen:
  no toda flor llega a fruto.

**Falta**

- Tablas 1 a 3 y fotos del artículo de la escala BBCH: el borrador leído no las trae. La versión publicada
  en la revista debería incluirlas.
- Temperatura base y días grado entre estados, medidos en Chile.
- Fechas por variedad y por zona al aire libre, de varias temporadas.
- Cuaja por variedad.
- El estudio regional de INIA Carillanca con días grado de La Araucanía, Los Ríos y Los Lagos (F11).

**Para revisar en terreno**

- Cuaja real en racimos marcados, y peso de fruto por variedad.
- Fecha de 51, 61, 65, 71, 81 y 891 por variedad: con dos temporadas ya se puede elegir la base.

**Para programar, por orden de respaldo**

1. Escala: agregar 891 a 899 y el estadio 9, y corregir el 59 pasando a 56 los registros antiguos.
2. Peso de fruto por variedad y pronóstico desde yemas.
3. Mediciones de yemas, ramillas y calibre en lugar de las de cañas.
4. Alerta de helada según estado.
5. Fichas de sanidad que faltan y umbrales.
6. Variedades nuevas.

No conviene cambiar todavía el calendario ni la temperatura base. Los textos de la escala que quedaron sin
comprobar se revisan al conseguir la tabla.

## 10. Fuentes

Consultadas el 2026-12-27.

| N.º | Autor, año y título | Enlace | ¿Se abrió? | Zona |
|---|---|---|---|---|
| F1 | INIA-INDAP, 2017. Manual de manejo agronómico del arándano (Boletín 371), con pauta de chequeo | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/f5e8c8a0-8bc7-4759-891a-4115523d82a4/content) | Sí | Chile |
| F2 | González, Subercaseaux y Ellena, 2013. Arándanos: productividad, calidad y condición en el sur de Chile (Boletín 277) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/937bfb9e-f886-4f9b-afc0-42dcbdeee97f/content) | Sí | La Araucanía a Los Lagos |
| F3 | González y Morales, 2022. Producción intensiva de berries en macetas en Maule (Boletín 474) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/5ee45ca7-0874-495c-a950-e138901b7568/content) | Sí | Maule |
| F4 | Defilippi y Ulloa, 2023. Calidad en arándanos: cosecha y postcosecha (Boletín 477) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/27fa787c-943c-4e6f-a26a-2699fbe64ca5/content) | Sí | Chile |
| F5 | Jil y Martínez-Lagos, 2022. Aspectos generales en producción de arándanos (Informativo 177) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/a0f66be6-e8fe-4456-b97e-57b90f8b7be8/content) | Sí | Sur de Chile |
| F6 | Díaz y otros. Muerte regresiva por Botryosphaeria en arándanos en Chile (cita superficie de Odepa, 2023) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/f7064340-b2e3-4a07-9e39-3e4369abd8b0/content) | Sí | Chile |
| F7 | Odepa, 2026. Boletín de fruta, marzo | [Odepa](https://www.odepa.gob.cl/publicaciones/boletines/boletin-de-fruta-marzo2026) | Sí | Chile |
| F8 | Patente USPP24606. Arándano «Ventura» | [Patente](https://patentimages.storage.googleapis.com/a3/9b/c8/5c64e930d6eeac/USPP24606.pdf) | Sí | EE. UU. |
| F9 | Michigan State University. Critical Spring Temperatures | [MSU](https://www.canr.msu.edu/blueberries/weather/critical-spring-temperatures) | No: el sitio bloquea; solo resumen | Michigan |
| F10 | Wichura, Koschnick, Jung, Bauer y Wichura, 2024. Escala BBCH de arándanos altos. Botany 102(11) | [doi:10.1139/cjb-2024-0036](https://cdnsciencepub.com/doi/10.1139/cjb-2024-0036) | Sí, borrador aceptado sin tablas ni fotos | Alemania; uso general |
| F11 | Estudios CropCheck de INIA Carillanca, y fenología de arándano en EE. UU. y Argentina | [CropCheck](https://biblioteca.inia.cl/server/api/core/bitstreams/f3bb9a89-8ed2-4fa0-bcac-dabf3563a1af/content) · [Fenología](https://researchgate.net/publication/287279112_Predicting_Flower_Phenology_and_Viability_of_Highbush_Blueberry) | No (acceso restringido); solo resumen | Sur de Chile · EE. UU. |
| F12 | Quintana y Morales. Manejo de la poda en arándanos | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/723b37e0-59f5-465a-88e0-7fdf3224a388/content) | Sí | Maule |
| F13 | Quintana y Morales. Yemas frutales en arándanos (Ficha 136) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/5ff30363-cc57-4af8-94a7-14592ee8097f/content) | Sí | Maule |
| F14 | Larraín, Salas y Graña. Plagas del arándano y generalidades de manejo | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/ffc9edb4-44b9-438b-8a46-af940b38de34/content) | Sí | Coquimbo |
| F15 | «Emerald» Southern Highbush Blueberry, 2008. HortScience 43(5) | [HortScience](https://journals.ashs.org/view/journals/hortsci/43/5/article-p1606.xml) | No: el sitio bloquea; solo resumen | Florida |
