# Ficha: cerezo dulce (*Prunus avium*)

- **Estado:** en curso. Escala BBCH, heladas, polinización, cuaja y sanidad se pueden programar; días
  grado, calendario y frío son útiles como valores iniciales, con las reservas indicadas.
- **Última revisión:** 2026-12-27
- **Zona a la que aplica:** Chile centro-sur, sobre todo Maule, Ñuble y Biobío.
- **Resumen:** hay escala BBCH oficial, fechas por variedad en Maule y Ñuble, y días grado por estado, aunque
  estos últimos medidos en la Patagonia. El cerezo tiene dos diferencias importantes con los berries:
  **florece antes de tener hojas** y muchas variedades **necesitan otra que las polinice**.

Los números F1, F2… remiten a la sección 11. Confianza: **Alta**, **Media** o **Baja** (reglas en
[`PLANTILLA.md`](PLANTILLA.md)). «Supuesto» marca lo deducido aquí.

## 1. Identidad

| Campo | Valor | Fuente | Confianza |
|---|---|---|---|
| Clave | `cerezo` | app | — |
| Nombre científico | *Prunus avium* | F1 | Alta |
| Tipo | Frutal de carozo, árbol caduco | F1 | Alta |
| Superficie en Chile | 77.766 ha en 2025; eran 39.645 ha en 2020 | F9 | Alta |
| Lugar entre los frutales | Primero, con 20,3 % de la superficie | F9 | Alta |
| Dónde da la fruta | Dardos (ramas muy cortas) y base de ramillas de un año | F3, F5 | Alta |
| Datos que la app debe pedir | Variedad, **portainjerto** y **polinizante** | F1 | Alta |

El portainjerto cambia el vigor, la entrada en producción y la cuaja; sin él, los datos de rendimiento no son
comparables entre cuarteles.

## 2. Escala BBCH

Escala completa, con nombres propios y los hitos marcados: **[`cerezo_bbch.csv`](cerezo_bbch.csv)**
(44 estados). Fuente: frutales de carozo, Meier et al. (1994), en la monografía BBCH (F2). Confianza alta.

- La escala se definió para guindo ácido, ciruelo, duraznero y damasco, y se usa también en cerezo dulce.
  Existe una específica del desarrollo floral (Fadón et al., 2015) que no se pudo leer.
- No usa los estadios 2 y 4.
- **No tiene 891 a 899.** Ese detalle es de frambuesa y arándano.

**Hitos para informes y pronóstico:** 57 punta blanca, 61 inicio de flor, 65 plena flor, 71 cuaja, 81 inicio de
color y **87 listo para cosecha**. El hito 891 de la app no sirve aquí.

### Cuidado: la flor va antes que la hoja

Las yemas florales se abren antes que las de hoja (F6). Un árbol puede estar en 65 y sus hojas recién en 10. La
sugerencia automática de la app castiga los códigos menores que el anterior («sin retroceso»), así que en
cerezo dejaría abajo estados de hoja correctos.

**Propuesta:** usar los estadios 0, 5, 6, 7, 8 y 9 como estado principal y anotar hojas y brotes (1 y 3) aparte.

## 3. Calendario esperado

| Variedad | Inicio de flor | Plena flor | Cuaja | Cosecha | Lugar y año | Fuente | Confianza |
|---|---|---|---|---|---|---|---|
| Lapins | 25 sep | 29 sep | 3 oct | 3 dic | Secano interior de Ñuble | F1 | Media |
| Lapins | 11 sep | 25 sep | falta | 9 dic | Romeral, Maule, 2003 | F4 | Media |
| Bing | 1 oct | 8 oct | 19 oct | 3 dic | Secano interior de Ñuble | F1 | Media |
| Bing | falta | 3 oct | falta | 3 dic | Romeral, 2003 | F4 | Media |
| Van | 26 sep | 2 oct | 16 oct | 3 dic | Secano interior de Ñuble | F1 | Media |
| Stella | 1 oct | 10 oct | 20 oct | 3 dic | Secano interior de Ñuble | F1 | Media |
| Kordia | 1 oct | 16 oct | 29 oct | 3 dic | Secano interior de Ñuble | F1 | Media |
| Regina | 10 oct | 22 oct | 5 nov | 16 dic | Secano interior de Ñuble | F1 | Media |
| Sweetheart | falta | 3 oct | falta | 18 dic | Romeral, 2003 | F4 | Media |
| Santina | falta | falta | falta | 3 dic | Romeral, 2003 | F4 | Media |

- Las fechas de Ñuble se **leyeron de un gráfico**: tienen unos 3 días de error. El texto del mismo boletín dice
  «mediados de octubre» para la plena flor y la cuaja de Regina, antes de lo que muestra el gráfico.
- En Romeral la cosecha se hizo en tres pasadas para 14 variedades: son fechas de cosecha, no de madurez
  exacta. Otra temporada en el mismo huerto dio Lapins el 17 de diciembre (F4).
- De plena flor a cosecha pasan 65 a 70 días (F5); en las fechas de Ñuble y Romeral, de 48 a 76.
- **Orden de floración** (confianza alta): Lapins primero; Bing, Van y Stella al medio; Kordia y Regina al final.
- Otras épocas: yema hinchada en agosto y septiembre; caída de hojas en abril y mayo (F4).

**Falta:** fechas de La Araucanía al sur, y de Santina y Regina en varias temporadas.

## 4. Días grado y frío

### Días grado, base 4,5 °C

Acumulados **desde yema hinchada** (F7, que cita a Hochmaier, 2014). Fórmula: media de mínima y máxima, menos 4,5.

| Estado | BBCH (supuesto) | Bing | Van | Lapins | Sweetheart |
|---|---|---|---|---|---|
| Primeras flores | 60 | 108 | 99 | 83 | 108 |
| Plena flor | 65 | 125 | 117 | 111 | 123 |
| Caída de pétalos | 67 a 69 | 181 | 174 | 176 | 177 |
| Cuaja | 71 | 210 | 208 | 204 | 225 |
| Cosecha | 87 | 805 | 765 | 852 | 916 |

Confianza **Media**: se midieron en el **sur de la Patagonia**, un clima más frío que el centro-sur de Chile, y
la guía advierte que faltaba validarlos en otros lugares. Son un buen punto de partida, no un pronóstico listo.

**Dos cambios que esto pide en la app:** base 4,5 °C en vez de 5 °C, y contar desde la fecha de yema hinchada
(51) de cada cuartel, en vez del 1 de septiembre. Contando desde septiembre, estos valores no calzan.

**Contradicción:** otra fuente da 300 a 700 días grado de yema hinchada a cosecha y crecimiento desde 7 °C
(citada en F4). Usa otra base, así que no se puede comparar.

### Frío invernal

| Variedad | Horas bajo 7 °C (F5) | Porciones de frío (F7) |
|---|---|---|
| Royal Dawn | 400 a 500 | bajo (20 a 40) |
| Brooks | 400 a 500 | 37 |
| Lapins | 400 a 500 | 45 a 66 |
| Santina | 600 a 800 | falta |
| Rainier | 600 a 800 | 45 |
| Sweetheart | 800 a 1.000 | 54 a 74 |
| Kordia | 1.000 a 1.400 | 67 |
| Regina | 1.000 a 1.400 | alto (60 a 80) |
| Bing | falta | alto (60 a 80) |

- Confianza Media: las horas vienen de una presentación universitaria y las porciones, de Australia.
- Las **porciones de frío** (modelo dinámico) son preferibles: se comparan mejor entre lugares (F7). Se cuentan
  del 1 de marzo al 31 de agosto y necesitan temperatura **por hora**; la app hoy guarda valores diarios.
- **Kordia sin frío suficiente no cuaja nada**, según experiencias en zonas cálidas (F1).

## 5. Heladas, lluvia y calor

Temperatura que daña el 10 % y el 90 % de las yemas en 30 minutos. Medidas en Bing, en EE. UU.

| Estado | BBCH (supuesto) | Daña 10 % | Daña 90 % | Fuente |
|---|---|---|---|---|
| Yema hinchada | 51 | −8,3 °C | −15,0 °C | F4, F8 |
| Costado verde | 53 | −5,6 °C | −12,8 °C | F8 |
| Punta verde | 54 | −4,0 °C | −10,0 °C | F4, F8 |
| Racimo cerrado | 55 | −3,3 °C | −8,3 °C | F4, F8 |
| Racimo abierto | 56 | −2,8 °C | −6,1 °C | F4, F8 |
| Punta blanca | 57 | −2,8 °C | −4,4 °C | F4, F8 |
| Plena flor | 65 | −2,2 °C | −3,9 °C | F4, F8 |
| Fin de floración | 69 | −2,2 °C | −3,9 °C | F4, F8 |
| Fruto recién cuajado | 71 | −1,0 a −1,5 °C | falta | F4, F5 |

Confianza **Alta** como guía. Coincide con lo visto en Maule: en Romeral, −3 °C en punta blanca dañó flores de
Lapins (F4). F5 da valores redondeados y para yema hinchada −11 °C; se prefieren los de la tabla.

| Condición | Efecto | Fuente | Confianza |
|---|---|---|---|
| Más de 20 mm de lluvia con fruta en la última etapa de crecimiento | Partidura | F5 | Media |
| Varios días sobre 30 °C en verano, tras la cosecha | Frutos dobles al año siguiente | F4 | Alta |
| Menos de 10 a 12 °C en floración | Las abejas casi no trabajan | F1 | Alta |

Una flor se puede fecundar durante muy poco: de 1 a 5 días (F5). La alerta de lluvia y frío en floración vale
tanto como la de helada.

## 6. Variedades y polinización

| Variedad | Código | Época de cosecha | Peso de fruto (g) | ¿Se poliniza sola? | Alelos S | Fuente |
|---|---|---|---|---|---|---|
| Lapins | LAP | Media | 8 a 9 | Sí | S1S4 | F1, F3 |
| Santina | SAN | Temprana | 10,9 | Sí | S1S4 | F3, F4, F5 |
| Regina | REG | Tardía | falta (25 a 29 mm) | No | S1S3 | F1, F3 |
| Kordia | KOR | Tardía | 8 a 10 | No | S3S6 | F1, F3 |
| Sweetheart | SWE | Tardía | 9,0 | Sí | S3S4 | F1, F3, F4 |
| Bing | BIN | Media | 8 a 10 | No | S3S4 | F1, F3 |
| Rainier | RAI | Media | 8 a 10 | No | S1S4 | F1, F3 |
| Van | VAN | Media | 7 a 9 | No | S1S3 | F1, F3 |
| Stella | STE | Media | 10,3 | Sí | S3S4 | F1, F3, F4 |
| Royal Dawn | ROD | Temprana | falta | falta | falta | F5 |
| Brooks | BRO | Temprana | 11,7 | falta | falta | F4, F5 |
| Skeena | SKE | Media | falta | **se contradicen** | S1S4 | F1, F3 |

Los pesos con un decimal son de Romeral 2003, con árboles de **muy poca carga**: en un huerto normal serán
menores. Confianza Media para ellos y Alta para el resto.

**Qué variedad poliniza a cuál** (F1, F3; confianza alta): dos variedades con los **mismos dos** alelos S no se
polinizan. Las que se polinizan solas sirven para todas si florecen a la vez.

- Bing no sirve con Lambert ni con Corazón de Paloma; Regina no sirve con Van.
- Kordia y Regina se usan juntas: florecen tarde y a la par, y solo comparten uno de los dos alelos.
- Lapins es universal, pero florece unos 8 días antes que Bing: **el calce de fechas importa tanto como los
  alelos**.

Con estos datos la app podría avisar si a un cuartel le falta polinizante.

**Skeena:** F3 la pone entre las que no se polinizan solas y F1 entre las universales. No usar sin confirmar.

## 7. Mediciones

| Medición | Unidad | Cómo se toma | Cuándo | Rango de referencia | Fuente | Confianza |
|---|---|---|---|---|---|---|
| Dardos y ramillas con fruta por árbol | n.º | Contar dardos con al menos 2 o 3 yemas florales | Receso, junio y julio | falta | F10 | Media |
| Yemas florales por dardo | n.º | Contar | Receso | 7,9 en Regina sobre Gisela 6 | F6 | Media |
| Flores por yema | n.º | Corte de yema o conteo en flor | Receso o 59 | 3,5 en Regina; hasta 5 | F3, F6 | Media |
| Flores sanas por dardo | n.º | Yemas × flores, sin contar las dañadas | Receso | < 15 bajo; 15 a 20 normal; 20 a 25 alto; > 25 excesivo | F6 | Media |
| Cuaja | % | Marcar 100 flores y contar los frutos | 65 a cosecha | Ver sección 8 | F3 | Alta |
| Peso de fruto | g | Promedio de una muestra | Cosecha | 7 a 12 | F1, F4 | Alta |
| Calibre | mm | Calibrador | Cosecha | 24 a 30 | F1, F4 | Alta |
| Sólidos solubles | °Brix | Refractómetro | Cosecha | 17 a 22 | F4 | Media |
| Largo de brotes | cm | Desde la cicatriz del año | Fin de crecimiento | 37 a 49 (Aysén) | F3 | Media |

El análisis de yemas se hace en al menos **30 plantas por cuartel**, en otoño o invierno y antes de podar (F11).

## 8. Rendimiento

La fórmula de la app cambia: primero se cuentan los dardos (F6, F10).

```text
flores por dardo = yemas florales por dardo × flores por yema sanas
kg por árbol     = dardos por árbol × flores por dardo × cuaja % × peso del fruto (g) ÷ 1000
t por hectárea   = kg por árbol × árboles por hectárea ÷ 1000
```

Otra vía, más estable, es el **coeficiente de producción**: gramos de fruta por dardo, tomado de las
temporadas anteriores del mismo cuartel (F10). La app ya guarda cosechas: podría calcularlo sola.

**Frutos cosechados por cada 100 flores**, INIA, Chile Chico, 2011 a 2013 (F3):

| Sweetheart | Lapins | Bing | Regina | Kordia |
|---|---|---|---|---|
| 52,4 % | 44,9 % | 31,7 % | 18,2 % | 8,3 % |

Confianza Media: es un dato chileno de tres temporadas, pero de Aysén. Lo que importa es la diferencia: el
80 % fijo de la app **inflaría Kordia unas diez veces**.

| Otro dato | Valor | Fuente | Confianza |
|---|---|---|---|
| Rendimiento medio de huertos en producción | 7,3 t/ha en 2019-20; 6,8 y 8,7 antes | F6 | Media |
| Meta de INIA para variedades nuevas, zona central | más de 15 t/ha | F12 | Media |
| Árboles por hectárea | 667 (5 × 3 m) a 2.700 en alta densidad | F5 | Alta |
| Colmenas | 4 a 6 (la fuente no dice por qué superficie; se entiende por hectárea) | F1 | Media |

**Estructuras en la foto:** sirven las de frambuesa (yema, botón, botón blanco, flor, flor pasada, fruto verde,
pintón y maduro). Los brotes no se cuentan para el rendimiento.

## 9. Plagas y enfermedades

**Ya tienen ficha en la app; basta asociarlas a cerezo:** cancro bacteriano (*Pseudomonas syringae*, la más
importante del cultivo en Chile), pudrición gris, *Phytophthora*, agalla del cuello, verticilosis (F1),
alternaria (F14), burrito de la vid, arañita bimaculada (F1) y *Drosophila suzukii* (F15).

**Faltan:**

| Nombre | Nombre científico | Tipo | Cómo se reconoce | Época | Fuente |
|---|---|---|---|---|---|
| Chape del cerezo | *Caliroa cerasi* | Plaga | Larva oscura, brillante y viscosa que raspa la hoja y deja las nervaduras | Nov a dic; feb a inicios de mar | F13 |
| Escama de San José | *Quadraspidiotus perniciosus* | Plaga cuarentenaria | Escamas en madera; aureola roja en fruta y brotes | Hasta 3 generaciones | F1 |
| Polilla oriental | *Cydia molesta* | Plaga | Brotes marchitos con goma; galerías en fruto | Brotes, sep a nov | F1 |
| Polilla de la manzana | *Cydia pomonella* | Plaga cuarentenaria | Galería hasta la semilla | Primavera y verano | F1 |
| Escolito | *Scolytus rugulosus* | Plaga | Galerías en madera de árboles débiles; goma | Octubre | F1 |
| Arañita roja europea | *Panonychus ulmi* | Plaga | Hojas moteadas; huevos en madera | Desde primavera | F1 |
| Pudrición morena | *Monilinia laxa* | Enfermedad | Flores y ramillas secas; fruta podrida y momias | Yema hinchada a caída de pétalos | F1 |
| Punteado de la hoja | *Coccomyces hiemalis* | Enfermedad | Puntos rojizos que se agrandan; hojas amarillas | Primavera y verano | F1 |
| Plateado | *Chondrostereum purpureum* | Enfermedad | Hojas plateadas y madera necrosada | falta | F16 |
| Corineo o tiro de munición | *Wilsonomyces carpophilus* | Enfermedad | Manchas que se desprenden y dejan agujeros | falta | F16 |
| Cancro por *Calosphaeria* | *Calosphaeria pulchella* | Enfermedad | Ramas que decaen de golpe, árboles adultos | falta | F17 |
| Virus | PNRSV y PDV | Enfermedad | Síntomas variables; menos producción | — | F1 |

- El cancro bacteriano se disemina con lluvia y viento, y es más activo de fines de otoño a inicios de
  primavera; entra por cicatrices de hojas y heridas (F1). Botar goma **no siempre** es cancro: también es
  respuesta a otros daños.
- El plateado también faltaba en arándano: una sola ficha sirve para los dos.
- **Falta:** umbrales de monitoreo. No se encontró una pauta como la de arándano.

## 10. Contradicciones, lo que falta y qué programar

**Contradicciones:** Skeena (sección 6), fechas de Regina (sección 3) y días grado (sección 4). Las horas de frío
también varían: una ficha comercial da 900 para Santina, frente a las 600 a 800 de F5.

**Falta:** días grado y porciones de frío medidos en Maule, Ñuble y Biobío; cuaja por variedad en esa zona; peso de
Regina; dardos por árbol; y los valores de referencia por variedad de F10, que venían en una imagen que no se
pudo abrir.

**Para revisar en terreno:** marcar 100 flores por variedad da la cuaja propia en una temporada. Anotar la fecha
de yema hinchada permite probar los días grado de la sección 4.

**Para programar, por orden de respaldo**

1. Escala `cerezo_bbch.csv`, hitos hasta 87 y hojas aparte de flor y fruto.
2. Variedades, con alelos y aviso de polinizante.
3. Alerta de helada por estado.
4. Rendimiento por dardos y cuaja por variedad.
5. Fichas de sanidad.
6. Días grado con base 4,5 °C desde yema hinchada, marcados como «referencia».

## 11. Fuentes

Consultadas el 2026-12-27.

| N.º | Autor, año y título | Enlace | ¿Se abrió? | Zona |
|---|---|---|---|---|
| F1 | Grau, 2007. Cultivo del cerezo en el secano interior de la Región del Bío-Bío (Boletín INIA 163) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/990e9f66-3ec9-4673-8b4c-459d0f75ed2f/content) | Sí | Ñuble |
| F2 | Meier (ed.), 2001. Monografía BBCH; frutales de carozo, Meier et al., 1994 | [Monografía](https://www.masaf.gov.it/flex/AppData/WebLive/Agrometeo/MIEPFY800/BBCHengl2001.pdf) | Sí | General |
| F3 | Hidalgo y Arribillaga, 2013. Ciclo fenológico reproductivo del cerezo (Boletín INIA 265) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/f2c094ac-4fe5-4a30-9182-90a821046799/content) | Sí | Chile Chico, Aysén |
| F4 | Mancilla, 2003. Fenología y calidad de catorce cultivares de cerezo dulce en Romeral (PUCV) | [Tesis](https://frutales.wordpress.com/wp-content/uploads/2011/01/ce-12-fenologia-del-cerezo-en-chile.pdf) | Sí | Maule |
| F5 | Ayala, 2016. Consideraciones agronómicas para el cultivo del cerezo (PUC) | [Presentación](https://cdn.www.gob.pe/uploads/document/file/1916220/Marlene%20Ayala-Cerezos-Chile_0.pdf.pdf) | Sí | Chile |
| F6 | Tapia, 2020. Potencial de floración y calidad de yemas | [Mundoagro](https://mundoagro.io/cl/potencial-de-floracion-mediante-analisis-de-fertilidad-y-calidad-de-yemas/) | Sí | Chile |
| F7 | Brunt y otros, 2017. Chill and heat requirements (Cherry Growers Australia) | [Guía](https://www.cherrygrowers.org.au/wp-content/uploads/2024/10/170614_Chill_Chapter_Production_Manual_Final.pdf) | Sí | Australia; días grado de Patagonia |
| F8 | Larsen, 2004. Sweet Cherry Bud Stages and Critical Temperatures (Colorado State University) | [CSU](https://labs.agsci.colostate.edu/minas/wp-content/uploads/sites/7/2025/09/budstagessweetcherry.pdf) | Sí | EE. UU. |
| F9 | Odepa, 2026. Boletín de fruta, marzo | [Odepa](https://www.odepa.gob.cl/publicaciones/boletines/boletin-de-fruta-marzo2026) | Sí | Chile |
| F10 | Mundoagro, 2025. Calidad en cerezos: la ecuación productiva | [Mundoagro](https://mundoagro.io/cl/calidad-en-cerezos-la-ecuacion-productiva-sigue-siendo-la-respuesta/) | Sí, sin sus tablas (imágenes) | Chile |
| F11 | PortalFrutícola, 2020. Potencial de producción, floración y cuaja (entrevista a INIA Rayentué) | [PortalFrutícola](https://www.portalfruticola.com/noticias/2020/07/31/cerezos-potencial-de-produccion-y-la-importancia-de-la-floracion-y-cuaja-en-arboles/) | Sí | Chile |
| F12 | Donoso, 2021. Mejora genética del cerezo dulce en Chile (INIA-Biofrutales) | [Presentación](https://pomaceas1.utalca.cl/wp-content/uploads/2021/12/Jose-Manuel-Donoso.pdf) | Sí | Chile |
| F13 | Devotto, 2017. Chape del cerezo (Ficha INIA 03) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/49976949-8cb5-48d4-b32d-f1cf30f2be2c/content) | Sí | Chile |
| F14 | INIA, 2021. Alternariosis en cerezos y ciruelos | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/ae4375a4-e54f-4c9b-89e9-ca34c55800fc/content) | Sí | Chile |
| F15 | PortalFrutícola, 2018. *Drosophila suzukii* en cerezos | [PortalFrutícola](https://www.portalfruticola.com/noticias/2018/11/22/drosophila-suzukii-podria-convertirse-en-la-plaga-mas-importante-para-los-cerezos-en-chile/) | No; solo resumen | Chile |
| F16 | INIA, 2006. Cerezos: principales enfermedades en la región del Maule (Boletín 141) | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/62f122bc-3a1c-41da-b3bf-1718c8a187b5/content) | Sí, en parte | Maule |
| F17 | Auger y otros, 2020. *Calosphaeria* canker en cerezo | [INIA](https://biblioteca.inia.cl/server/api/core/bitstreams/92daf13d-8aa1-4693-9682-37a986653955/content) | Sí | Chile |
