# Ficha: avellano europeo (*Corylus avellana*)

- **Estado:** en curso. Los tres seguimientos, las variedades, los polinizantes, el calendario y la sanidad se
  pueden programar. Faltan la escala BBCH, los días grado y la cuaja.
- **Última revisión:** 2026-12-28
- **Zona a la que aplica:** Chile centro-sur, de Maule a Los Lagos; sobre todo Ñuble y La Araucanía.
- **Resumen:** hay mucha información chilena de INIA. El avellano se sigue de otra forma que los berries:
  **florece en pleno invierno**, tiene **flores masculinas y femeninas separadas** y **ninguna variedad se
  poliniza sola**. Pide tres seguimientos a la vez: hojas, flor femenina y fruto, y flor masculina.

Los números F1, F2… remiten a la sección 11. Confianza: **Alta**, **Media** o **Baja** (reglas en
[`PLANTILLA.md`](PLANTILLA.md)). «Supuesto» marca lo deducido aquí.

**Dos palabras que se repiten:** el **amento** es la flor masculina, colgante, que suelta el polen. El
**glomérulo** es la flor femenina, una yema con un penacho rojo; de ella sale el racimo de avellanas.

## 1. Identidad

| Campo | Valor | Fuente | Confianza |
|---|---|---|---|
| Clave | `avellano` | app | — |
| Nombre científico | *Corylus avellana* | F1 | Alta |
| Tipo | Frutal de nuez, árbol o arbusto caduco | F1 | Alta |
| Superficie en Chile | 49.264 ha en 2025; eran 24.430 ha en 2020 | F2 | Alta |
| Lugar entre los frutales | Segundo, con 12,9 % de la superficie | F2 | Alta |
| Variedades principales | Barcelona cerca de 60 % y Tonda di Giffoni cerca de 40 % (2018) | F3 | Media |
| Dónde da la fruta | Racimos sobre madera del año anterior | F4 | Alta |
| Datos que la app debe pedir | Variedad, **polinizantes** y año de plantación | F5 | Alta |

No confundir con el avellano chileno (*Gevuina avellana*), que es otra especie.

## 2. Estados

**[`avellano_estados.csv`](avellano_estados.csv)**: 21 estados en tres escalas separadas, de la guía de
INIA Carillanca de 2025 (F1). Confianza alta para los estados y su orden.

| Seguimiento | Estados | Se observa en |
|---|---|---|
| Flor femenina y fruto | 8 (`FE1` a `FE8`) | La variedad principal |
| Flor masculina | 5 (`MA1` a `MA5`) | Los polinizantes |
| Hojas | 8 (`HO1` a `HO8`) | La variedad principal |

- La guía usa R1 a R8, **otra vez** R1 a R5, y V1 a V8. Aquí se cambiaron los prefijos para que no choquen.
- **Error de la guía:** los nombres del primer estado de cada flor parecen intercambiados. La foto de la flor
  femenina dice «aparición de los amentos», y la del amento recién formado, «inicio de floración». En el
  archivo están corregidos (supuesto, a partir de las fotos).
- Las descripciones y las épocas del archivo se redactaron aquí con F1, F5, F6 y F7. Las épocas son de Barcelona
  y aproximadas; donde ninguna fuente da la fecha del estado, son un supuesto.

**Hitos propuestos (supuesto):** `MA4` amentos soltando polen, `FE2` plena flor femenina, `HO3` brotación,
`FE4` engrosamiento del ovario, `FE7` fruto maduro y `FE8` caída de fruto, que marca la cosecha.

**Escala BBCH: falta.** Existe una (Paradinas et al., 2022, F15), pero no se pudo leer, y su resumen se
contradice en la cantidad de estados. No inventar equivalencias mientras tanto.

### Qué cambia en la app

- Un cuartel puede estar a la vez en plena flor femenina, con amentos secos y con las yemas de hoja cerradas.
  **Un solo estado por cuartel no alcanza.**
- La flor va mucho antes que la hoja. La regla «sin retroceso» debe aplicarse dentro de cada seguimiento.
- Los códigos no son números BBCH: no sirven para restar ni promediar.
- La polinización es en junio y julio, y la cosecha termina en abril. Conviene que la temporada parta en
  **mayo** (supuesto); con el 1 de abril, la cosecha de Barcelona quedaría partida en dos.

## 3. Calendario esperado

### Ciclo de Barcelona en La Araucanía (F6)

| Época | Qué pasa | Estado (supuesto) |
|---|---|---|
| 1 jun a 31 jul | Polinización | `FE2`, `MA4` |
| 1 ago | Inicio de brotación | `HO3` |
| 15 oct a 15 nov | Desarrollo del ovario y cuaja | `FE4` |
| 15 nov a 15 dic | Inicio de crecimiento del fruto | `FE5` |
| 15 ene a 15 feb | Llenado y maduración | `FE6` |
| 15 feb | Inicio de caída de frutos | `FE8` |
| 15 mar a 30 abr | Cosecha | `FE8` |
| 15 abr | Inicio de caída de hojas | `HO7` |
| 1 a 15 may | Caída de hojas | `HO8` |

Confianza **Media**: son fechas generales de un esquema, no de una temporada medida.

### Floración y cosecha por variedad en Chillán (F7)

| Variedad | Suelta polen | Flor femenina receptiva | Brotación | Cosecha |
|---|---|---|---|---|
| Barcelona | fin may a ini jul | 2.ª quincena jun a fin jul | Media a tardía | 1.ª semana feb a fin mar |
| Tonda di Giffoni | fin may a med jul | 1.ª semana jun a fin jul | Precoz | med feb a med mar |
| Tonda Gentile delle Langhe | med may a med jun | fin jun a ini ago | Precoz | fin ene a 2.ª quincena feb |
| Tonda Romana | fin may a ini jul | ini jun a 1.ª quincena jul | Media a tardía | fin ene a med mar |
| Negret | fin may a ini jul | ini jun a med jul | falta | 1.ª quincena feb a fin mar |
| Morell | fin jul a fin ago | fin jul a fin ago | Media | 2.ª semana feb a 2.ª quincena mar |
| Daviana | fin jul a fin ago | ini ago a fin ago | Tardía | fin feb a med mar |
| Amarillo (local) | fin jun a med ago | 2.ª quincena jun a ini ago | Media | 1.ª semana feb a fin mar |
| Verde (local) | med jul a 2.ª quincena ago | fin jun a ini ago | Media | 2.ª semana feb a fin mar |

Confianza **Media**: evaluadas en Chile, pero el manual es de 2003. En La Araucanía la cosecha de Barcelona
empieza más de un mes después.

**Cuándo se forma la avellana** (F5): la flor recibe el polen en invierno, pero **la fecundación ocurre 4 a 5
meses después**, de fines de noviembre a mediados de enero. La cáscara termina de crecer entre fines de enero y
principios de febrero, y la semilla, de mediados de febrero a principios de marzo.

**Contradicción:** F6 pone la cuaja en octubre y noviembre, antes de la fecundación que describe F5.
Probablemente F6 llama cuaja al engrosamiento del ovario (supuesto). Por eso `FE4` **no debe llamarse
«cuaja»** en la app.

## 4. Días grado y frío

**Días grado: falta.** No se encontró ningún valor medido en Chile. El resumen de la escala BBCH usa **base
2 °C desde el 1 de enero**, en el hemisferio norte (F15, no leído). No equivale a la base 5 °C de la app.
**No mostrar días grado en avellano por ahora.**

### Frío invernal

| Parte de la planta | Horas bajo 7 °C | Fuente | Confianza |
|---|---|---|---|
| Amentos | 500 | F6 | Media |
| Yemas mixtas (con flor femenina) | 700 | F6 | Media |
| Yemas de hoja | 700 a 1.200 | F6 | Media |
| Planta completa, valor práctico | 1.200, contadas entre 5 y 7 °C | F4 | Media |

F4 y F6 cuentan las horas de forma distinta, así que no se comparan directamente. En Barcelona, la falta de
frío hizo caer amentos antes de tiempo en la zona central en 2015 (F6).

## 5. Heladas, lluvia, viento y calor

| Condición | Efecto | Fuente | Confianza |
|---|---|---|---|
| Menos de −8 °C en invierno | Daña las flores femeninas | F6 | Media |
| Menos de −5 °C con la flor femenina abierta | Puede dañarla | F4 | Media |
| Menos de −1 °C con brotes de 2 a 3 hojas | Daña el brote | F6 | Media |
| Cerca de 21 °C con amentos en receso | Puede dañarlos | F4 | Baja |
| Lluvia persistente en polinización | Frena y lava el polen | F5, F8 | Alta |
| Más de 35 °C con aire seco | Quema hojas | F4, F6 | Alta |
| Viento fuerte | Dobla árboles, bota hojas, amentos y frutos | F9 | Alta |
| Lluvia en cosecha | Más hongos en la avellana caída | F9 | Alta |

**Contradicción:** F6 da −8 °C y F4 da −5 °C para la flor femenina. **Propuesta:** avisar en −5 °C con `FE1` a
`FE3`, y en 0 °C desde `HO3`, como margen sobre −1 °C (supuesto).

Las heladas de primavera e inicios de verano dañaron avellanos de brotación temprana en La Araucanía durante
tres temporadas seguidas, hasta 2023, sobre todo árboles nuevos (F8). Tonda di Giffoni brota temprano.

La mejor alerta propia de este cultivo sería la de **lluvia en junio y julio**: avisa que la polinización puede
quedar corta.

## 6. Variedades y polinización

| Variedad | Código | Peso con cáscara (g) | Pepa (% del peso) | Frutos por racimo | Alelos | Polen |
|---|---|---|---|---|---|---|
| Barcelona | BAR | 3,3 a 3,5 | 39 a 42 (F7: 46) | 3,2 | 1-2 | 1 |
| Tonda di Giffoni | TGI | 2,4 a 2,5 | 45 a 47 | 2,8 | 2-7 | 2 |
| Tonda Gentile delle Langhe | TGL | 2,4 a 2,9 | 45 a 50 | 2,9 | 2-7 | 7 |
| Tonda Romana | TRO | 3,6 | 45 | 3,2 | se contradicen | 10-20 |
| Montebello | MON | 2,9 | 40 | 2 | 1-2 | 1 |
| Negret | NEG | 2,0 | 48 | 2,5 | 10-20 | 10 |
| Morell | MOR | 2,1 a 2,3 | 43 a 46 | 3 | falta | falta |
| Daviana | DAV | 2,5 | 53 | 1 | 3-11 | 3 |
| Lewis | LEW | falta | falta | falta | 3-8 | 3-8 |
| Willamette | WIL | 2,9 | 50 | 1 a 5 | 1-3 | 3 |
| Jefferson | JEF | 3,4 | 47 | falta | 1-3 | 3 |
| Yamhill | YAM | 2,3 | 46 | falta | falta | falta |

Pesos y porcentajes: F3 y F7. Alelos: F10 y F3. Confianza Media; las cuatro últimas se crearon en Oregón y
sus datos no son de Chile. El código es una propuesta.

### Qué variedad poliniza a cuál

**Regla** (F10, confianza alta): el polen no sirve si su alelo coincide con **alguno de los dos** de la flor que
lo recibe. No funciona igual en los dos sentidos: **Barcelona poliniza a Tonda di Giffoni, pero Giffoni no
poliniza a Barcelona.**

| Variedad principal | La polinizan | No la polinizan |
|---|---|---|
| Barcelona | TGL, Romana, Negret, Casina, Butler, Daviana, Hall's Giant, Willamette, Clark | Barcelona, Ennis, Montebello, **Tonda di Giffoni** |
| Tonda di Giffoni | Barcelona, Ennis, Montebello, Romana, Negret, Casina, Butler, Daviana, Hall's Giant, Willamette, Lewis, Clark | Tonda di Giffoni |

Además tienen que florecer a la vez. Daviana suelta polen a fines de julio y agosto: sirve para el final de la
floración de Barcelona y Giffoni, no para el inicio.

**No usar sin confirmar:**

- **TGL sobre Giffoni:** la tabla de F10 y F5 las dan por compatibles, pero sus alelos (polen 7, flor 2-7) dicen
  lo contrario según la misma regla.
- **Lewis sobre Barcelona:** compatible en la tabla de F10, incompatible en el texto de F3.
- **Tonda Romana:** F10 le asigna 2-23 como flor y 10-20 como polen, lo que no calza en una misma planta.

**En el huerto** (F10, confianza alta): 10 a 15 % de polinizantes, al menos 2 variedades (ideal 3), a no más de 15
a 20 m. A 5 × 4 m son 450 árboles principales y 50 polinizantes por hectárea.

La app podría avisar tres cosas: falta un polinizante compatible, hay menos de 10 %, o las fechas no calzan.

## 7. Mediciones

| Medición | Unidad | Cómo se toma | Cuándo | Referencia | Fuente | Confianza |
|---|---|---|---|---|---|---|
| Estado de cada seguimiento | % por estado | 3 árboles por cuartel y 4 ramas por árbol, una por punto cardinal; vale el estado más frecuente | Cada 10 a 15 días; más seguido en flor y cuaja | — | F1 | Alta |
| Racimos por árbol | n.º | Contar | `FE6`, enero (supuesto) | falta | — | — |
| Frutos por racimo | n.º | Contar | `FE6` | 1 a 3,2 según variedad | F3, F7 | Media |
| Avellanas vanas | % | Partir una muestra y contar las vacías | Cosecha | 6 a 13 en Barcelona | F3 | Media |
| Peso con cáscara | g | Promedio de una muestra | Cosecha | Sección 6 | F3, F7 | Media |
| Pepa (rendimiento industrial) | % | Peso de pepa ÷ peso con cáscara | Cosecha | 39 a 50 | F3, F7 | Alta |
| Humedad de la avellana | % | Medidor | Tras secar | 5 a 6 para guardar | F9 | Alta |
| Galerías de burrito | n.º por árbol | Retirar corteza de cuello y tronco | Todo el año | Sin umbral | F11 | Alta |

**Primera versión de estas mediciones:** estado, racimos, frutos por racimo, vanas y pepa.

## 8. Rendimiento

```text
kg por árbol     = racimos por árbol × frutos por racimo × peso con cáscara (g) ÷ 1000
t por hectárea   = kg por árbol × árboles productivos por hectárea ÷ 1000
t de pepa        = t por hectárea × pepa %
```

Es un **supuesto**: no se encontró una fórmula publicada. Se cuentan racimos ya formados porque falta un
porcentaje de cuaja para partir desde la flor. El 80 % de la app **no se debe usar aquí**. Las avellanas vanas
pesan poco: si el peso se tomó solo con llenas, hay que descontar las vanas.

### Rendimiento con cáscara, por edad

| Año del huerto | Proyección para Barcelona, zona sur (F12) | Ensayo en Río Claro, Maule (F13) | Ensayo en Quilaco, Biobío (F13) |
|---|---|---|---|
| 3 | 200 kg/ha | cerca de 1.000 | falta |
| 4 | 600 | 2.251 | 1.088 |
| 5 | 1.000 | 2.067 | 1.377 |
| 6 | 1.500 | — | — |
| 7 | 2.000 | — | — |
| 8 | 2.500 | — | — |
| 9 | 3.000 | — | — |

- La proyección es de 2010 y supone 666 árboles/ha. Los ensayos son de Barcelona, calculados a esa densidad;
  el de Río Claro estaba muy protegido del viento.
- **Confianza Media.** En huertos reales de 4 años de la zona sur, el promedio fue 366 kg/ha, con máximo de 830
  (F12).
- Barcelona ronda los 3.000 kg/ha en régimen y a veces pasa de 4.000 (F5). Tonda di Giffoni rinde menos en el
  sur: 1.993 frente a 3.117 kg/ha acumulados entre 2012 y 2015 en Vilcún (F3).
- Árboles por hectárea: 400 a 800 (F12, F14).
- Barcelona puede alternar un año bueno y uno malo (F13).

**Estructuras en la foto:** amento, glomérulo, racimo verde y avellana en el suelo. Ninguna existe hoy entre las
de la app. El racimo se tapa con hojas y brácteas: una foto **contará de menos**.

## 9. Plagas y enfermedades

**Ya tienen ficha en la app; basta asociarlas a avellano:** los dos burritos *Aegorhinus superciliosus* y
*A. nodipennis* (la plaga principal), *Phytophthora*, cancro bacteriano y agalla del cuello (F9). Armilariosis
falta en la app y ya se había pedido para arándano: una ficha sirve para ambos.

**Faltan:**

| Nombre | Nombre científico | Tipo | Cómo se reconoce | Época | Fuente |
|---|---|---|---|---|---|
| Tizón bacteriano | *Xanthomonas arboricola* pv. *corylina* | Enfermedad, la principal | Manchas angulares acuosas en hojas, yemas y brotes secos, cancros en ramillas | Crecimiento activo con humedad | F9 |
| Muerte regresiva | *Diaporthe australafricana* | Enfermedad | Ramillas que se secan desde la punta; cancro en la base de árboles de 1 a 3 años | falta | F9 |
| Atizonamiento por *Diplodia* | *Diplodia coryli* | Enfermedad | Brotes secos y cancros grisáceos en ramas | falta | F9 |
| Oídio | *Phyllactinia guttata* | Enfermedad | Polvillo blanquecino en hojas | falta | F16 |
| Pudrición por *Cylindrocarpon* | *Cylindrocarpon* sp. | Enfermedad | Madera rojiza en cuello y raíces, junto a galerías de burrito | falta | F16 |
| Pulgón del avellano | *Myzocallis coryli* | Plaga | Amarillo claro, 1,3 a 2,2 mm, bajo la hoja; mielecilla y fumagina | Primavera a otoño | F9 |
| Sierra | *Callisphyris macropus* | Plaga ocasional | Ramas muertas; galería de 8 a 9 mm con aserrín | Aserrín de mediados de verano a otoño | F9 |
| Chicharra grande | *Tettigades chilensis* | Plaga ocasional | Heridas de postura en ramillas de hasta 2,5 cm | Dic y ene | F9 |
| Chinche verde | *Nezara viridula* | Plaga ocasional | Manchas oscuras en el fruto; pepa amarga | Desde que crece el fruto | F9 |
| Chinche parda | *Leptoglossus chilensis* | Plaga cuarentenaria | Patas traseras con forma de hoja; hunde el tejido que pica | falta | F9 |

**Problemas sin parásito**, útiles como ficha: avellanas vanas, mancha café del fruto, amentos agrupados y
amentos deformes. Los dos últimos se asocian a calor durante la formación de la flor (F9).

**Vigilar:** el tizón oriental del avellano (*Anisogramma anomala*) y la arañita de la yema (*Phytoptus
avellanae*) no estaban en Chile según F7 y F9 (2003 y 2018). No confundir el primero con el tizón bacteriano.

### Burritos: cómo buscarlos en avellano

- **Buscar en el cuello y el tronco, no con pala en el suelo.** En avellano las larvas casi nunca están en el
  suelo, al revés que en los berries; cavar da falsos «sin plaga» (F11).
- Se cortan los rebrotes de la base, se retira la corteza con formón o hacha de mano y se siguen las galerías. Si
  el aserrín está húmedo, la galería es reciente (F11).
- Los adultos salen sobre todo en **octubre, enero y marzo** en La Araucanía, con 7 a 10 días de diferencia entre
  una región y la siguiente hacia el sur (F17).
- De día los adultos se esconden y se hacen los muertos: revisar de día subestima la plaga (F17).
- **Dos larvas en la raíz principal bastan para matar un árbol** (F9).
- **Contradicción:** F9 (2018) describe larvas subterráneas, en raíces y cuello. F11 (2024) las encontró en
  cuello y tronco tras seis años de monitoreo. Se prefiere F11.

La ficha de la app describe las larvas en raíces y corona, lo correcto para berries. En avellano debe cambiar.

**Falta:** umbrales de monitoreo. No se encontró ninguno.

## 10. Contradicciones, lo que falta y qué programar

**Contradicciones:** primer estado de cada flor (sección 2), fecha de la cuaja (3), daño por frío en flor (5),
tres casos de polinización (6), pepa de Barcelona (6) y dónde están las larvas (9).

**Falta:** escala BBCH, días grado, porcentaje de cuaja, racimos por árbol, umbrales de plagas y fechas medidas
por temporada. Tampoco se pudo leer un estudio de fenología de Parral de 1998: INIA solo publica su ficha.

**Para revisar en terreno:** contar racimos y frutos por racimo en 3 árboles en enero, y pesar la cosecha de
esos mismos árboles, daría en una temporada la referencia que falta.

**Para programar, por orden de respaldo**

1. Tres seguimientos separados, con `avellano_estados.csv`.
2. Variedades y aviso de polinizante, sin los tres casos dudosos.
3. Fichas de sanidad y la forma de buscar burritos en avellano.
4. Calendario por fecha y temporada desde mayo.
5. Alertas de lluvia en polinización y de helada.
6. Rendimiento por racimos, marcado como «estimación».

No programar todavía: días grado, BBCH ni conteo de racimos por foto.

## 11. Fuentes

Consultadas el 2026-12-27 y el 2026-12-28.

| N.º | Autor, año y título | Enlace | ¿Se abrió? | Zona |
|---|---|---|---|---|
| F1 | Neumann y González, 2025. Fenología del avellano europeo (INIA Carillanca, N.º 216) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/d1bbb247-5607-4273-91f3-d2a3228c1d30/content) | Sí | Chile |
| F2 | Odepa, 2026. Boletín de fruta, marzo | [Odepa](https://www.odepa.gob.cl/publicaciones/boletines/boletin-de-fruta-marzo2026) | Sí | Chile |
| F3 | Ellena y otros, 2018. Cultivo del avellano europeo en Chile: variedades | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/70948dcd-7ccc-4f99-b7fe-73260e826ec9/content) | Sí | Sur de Chile; variedades nuevas, Oregón |
| F4 | Reyes, Lavín y Avilés, 2014. Frutales de nuez para el secano interior del Maule (Boletín 301) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/b585fe31-5dda-4b9f-a51e-9729bfa2ce73/content) | Sí, en parte | Maule |
| F5 | Ellena, 2010. Polinización y manejo del avellano europeo (Boletín 202) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/0e5efef3-863a-43c8-a5ec-d631756ec85a/content) | Sí, en parte | Sur de Chile |
| F6 | Ellena y otros, 2018. Cultivo del avellano europeo en Chile: clima | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/56c0d9fb-b755-4cad-b436-ef7d45573c75/content) | Sí | La Araucanía |
| F7 | Grau, 2003. Avellano europeo: manual de plantación y manejo (Boletín 108) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/f7b1a496-162b-4fe6-a8a4-bd794bc04b45/content) | Sí, en parte | Chillán |
| F8 | Ellena, 2023. Variabilidad climática y frutales en La Araucanía (Campo Sureño) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/7e53b163-d5d7-42d3-86de-75e36277900c/content) | Sí | La Araucanía |
| F9 | Aguilera y otros, 2018. Cultivo del avellano europeo en Chile: plagas, enfermedades y desórdenes | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/993a0703-4f0b-4c12-b6b6-d0beab5aa122/content) | Sí | Sur de Chile |
| F10 | Ellena y otros, 2018. Cultivo del avellano europeo en Chile: polinización | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/8b01bdd2-e435-453d-88e1-482189584948/content) | Sí | Sur de Chile |
| F11 | Navarro y otros, 2024. Monitoreo de larvas de *Aegorhinus*, parte 3 (Informativo 207) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/0a9c1773-218f-4224-9e5b-e6c6fef2a5ef/content) | Sí | Biobío a Los Lagos |
| F12 | Ferrada, 2010. Avellano europeo en La Araucanía: primeros resultados productivos y económicos (Boletín 203) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/198664f7-5da8-4e63-bf37-a694b818a027/content) | Sí, en parte | Zona sur, 26 huertos |
| F13 | Grau y Rodríguez, 2005. Rendimientos preliminares del avellano europeo (Tierra Adentro) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/f1807ae8-58f6-4bb6-8c20-fc0d4b678e0f/content) | Sí | Maule y Biobío |
| F14 | Ellena y otros, 2018. Cultivo del avellano europeo en Chile: establecimiento | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/8f6e661f-0bdd-463a-9334-464dcf02e12c/content) | Sí, en parte | La Araucanía |
| F15 | Paradinas y otros, 2022. Escala BBCH del avellano (*Scientia Horticulturae* 296, 110902) | [Artículo](https://doi.org/10.1016/j.scienta.2022.110902) | **No**; solo resumen | Hemisferio norte |
| F16 | Galdames, 2022. Enfermedades del avellano europeo y control preventivo | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/780deba3-35f2-4fd5-9d9b-329de2790000/content) | Sí | Chile |
| F17 | Navarro y otros, 2024. Monitoreo de larvas de *Aegorhinus*, parte 1 (Informativo 205) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/fc2a6762-27b1-436a-8186-87ab7882d3e2/content) | Sí | Biobío a Los Lagos |
