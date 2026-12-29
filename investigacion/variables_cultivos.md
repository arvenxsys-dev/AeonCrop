# Variables por cultivo

[`variables_cultivos.csv`](variables_cultivos.csv) junta los valores de las trece fichas para programarlos sin interpretar textos.
Revisado el 2026-12-29. Las fuentes completas están al final de cada ficha.

## Cómo leer la tabla

| Columna | Qué trae |
|---|---|
| `cultivo` | Clave de la app, igual que en `crops.py` |
| `variable` | Nombre del dato. Un rango va en dos filas: `…_min` y `…_max` |
| `valor` | Un solo valor, con punto decimal |
| `unidad` | Las fechas van como `MM-DD` (mes y día), sin año |
| `condicion` | Variedad, zona, destino o seguimiento al que se aplica. Vacía: vale para todo el cultivo |
| `fuente` | Ficha y número de fuente. «app» es un valor que ya tenía la app |
| `confianza` | alta, media, baja, supuesto o falta |
| `nota` | Lo que hay que saber antes de usarlo |

- Con confianza **baja** o **supuesto**, el valor es provisional: mostrarlo como sugerencia que se puede cambiar.
- Si la nota dice «Confirmar antes de usar» o «No usar en cálculos», vale aunque la confianza sea alta.
- Un valor vacío con confianza **falta** no tiene respaldo. No reemplazarlo por el valor de frambuesa: se oculta el cálculo o se pide el
  dato a la persona.
- **`no_aplica`** significa que ese dato no tiene sentido en el cultivo.
- Puede haber varias filas de una misma variable. Elegir la de la variedad o zona del cuartel.
- `calendario_65`, `dias_grado_a_65` y `dias_a_65` son la fecha, los días grado y los días hasta el código 65.
- `hito_01`, `hito_02`… son los hitos de los informes, en orden: el código va en `valor` y el nombre en `nota`.
- `medicion` es lo que se mide en cada cultivo: el nombre va en `valor` y el momento en `condicion`.
- `hallazgo_rapido` es una lista propuesta para los botones de hallazgos; el orden y la selección son supuestos.
- `intervalo_cosecha` y los umbrales de cambio entre temporadas faltan en todos: no hay base para variarlos.
- En trigo, `dias_grado_etapa_50` se refiere a la etapa 50 a 59 completa, no a un código exacto.

## Temporada: una sugerencia, no un límite

`inicio_temporada` solo sirve para agrupar informes y proponer un inicio.

- Los inicios de la tabla se aprobaron el 2026-12-29 como sugerencia. Siguen siendo supuestos, no datos medidos.
- La persona puede cambiarlo por cuartel.
- Ningún registro se rechaza, esconde ni borra por quedar fuera.
- Una cosecha no se debe partir en dos porque cambió la fecha.
- `por_cuartel` indica que manda la siembra, la plantación o el trasplante.
- Las cosechas de cada cultivo son guías por zona. Tampoco limitan lo que se puede anotar.

## Días grado

`inicio_dias_grado` puede ser:

- Una fecha, como `09-01`: se cuenta desde ese día.
- `yema_hinchada`: desde que el cuartel llega a ese estado. Su código está en `inicio_dias_grado_codigo`; la escala del
  nogal no lo tiene y hay que pedir la fecha.
- `siembra`, `plantacion`, `trasplante`: desde esa fecha del cuartel.

Si la fecha no está registrada, no se calcula.

`metodo_dias_grado` puede ser:

- `media_menos_base`: lo que hace hoy la app, máximo entre 0 y media − base.
- `recortar_extremos` (cranberry): la máxima se corta en el tope y la mínima se sube a la base **antes** de promediar.
  Ejemplo con base 5 y tope 29,4: un día de 2 a 33 °C queda en (29,4 + 5) ÷ 2 − 5 = 12,2. La app hoy daría 12,5.

Si cambia la base, el inicio o el método de un cultivo, sus acumulados anteriores ya no se comparan con los nuevos:
hay que recalcularlos todos.

## Las tres dudas principales

**Arándano: ¿qué base usar?** Lo encontrado no alcanza para decidir con seguridad. Los 5 °C de la app no tienen respaldo.
Tres trabajos en otras zonas dan de 7 a 8 °C, pero solo se leyeron en resumen, e INIA usó 10 °C en estudios del sur.
**Decidido el 2026-12-29:** usar 7 °C, marcado como provisional, y compararlo con las fechas de floración propias.

**Cranberry: color y tope.** El tope se aplica a la máxima del día. No hay fecha de color para Chile; corrida desde
Massachusetts, sería desde marzo. No conviene pronosticar el color con días grado.

**Frambuesa: ¿sirve el 1 de abril?** No para las remontantes: su segunda cosecha llega a mediados de abril al aire libre
y hasta mayo con cubierta, y quedaría partida entre dos temporadas. **Decidido el 2026-12-29:** 1 de junio, como sugerencia.
