# AeonCrop · guía para los chats de Claude

Todo en español: interfaz, comentarios, commits y respuestas. La persona usuaria no es programadora:
respuestas cortas y en lenguaje simple.

## Objetivo

Cuaderno de campo para ensayos de berries (frambuesa, arándano y cranberry): anotar en terreno y sin
conexión los estados fenológicos (BBCH), mediciones, fotos, rendimiento y cosecha; ubicar los ensayos
con GPS, y sacar informes. App Android (Python + Kivy/KivyMD) y web (JavaScript, `web/`) que comparten
los datos por el Google Drive de cada persona. Rumbo: una app universal, donde cada persona crea su
propio predio. Detalle en `README.md`; ideas en `IDEAS.md`.

## Estado actual (enero de 2027)

- Última versión: APK 1.2.383 y web publicada (https://arvenxsys-dev.github.io/AeonCrop/aeoncrop/),
  las dos desde `claude/lab-1.2`. Aún sin probar en teléfono.
- Lo más reciente: temporada con inicio movible; reglas propias de arándano y cranberry; calculadora de
  cosecha; Seguimiento GPS a pantalla completa con avisos de sonido y vibración; «Ajustar con GPS»
  (inicio y fin de hileras y de cada parcela, también caminando) en app y web; ordenar hileras sin
  perder sus marcas; anotar la hilera real de cada hilera; guardar mientras se sincroniza ya no pierde
  datos (diseños, cosecha, IA+ y registros).

## Decisiones tomadas, y por qué

- **Un coordinador integra y compila**: nadie pisa el trabajo de otro y solo sale lo probado.
- **Se compila o publica solo cuando la persona lo pide**, y cada push lleva `[skip ci]`: cada
  compilación gasta tiempo y cupo.
- **Repositorio público**: nada de datos personales, claves ni datos de una empresa o predio.
- **Drive compartido con la app estable (PhenoRubus)**: solo se agregan tablas o campos; lo guardado no
  se cambia ni se convierte. Por eso la temporada libre se calcula al leer (lo guardado sigue en
  abril-marzo).
- **Cultivos** (según las fichas de `investigacion/`): arándano con T base 7 °C, provisional; inicio
  sugerido de temporada el 1 de junio en frambuesa y arándano y el 1 de julio en cranberry; cranberry
  con el método de Wisconsin (tope de 29,4 °C). Frambuesa ya no ofrece los estados 82, 83 y 87 (los
  guardados se conservan) y los textos de 09, 65 y 69 no se cambian.
- **Hileras**: con el norte arriba, la Hilera 1 es la más al oeste (ver Reglas del código).
- **GPS**: las marcas del teléfono pesan según su precisión, o «tal cual» si la persona lo elige; el
  ajuste se guarda solo y siempre se puede volver a como estaba. Imagen satelital de Esri por defecto;
  Mapbox es opcional, con la clave de la persona guardada solo en su teléfono.
- **Cupo**: el coordinador usa el modelo más alto; los otros chats, uno más simple (Sonnet), con
  conversaciones cortas: lo que hay que saber vive en esta guía y en el código, no en el chat.
- **Sincronización**: un guardado nunca pisa algo más nuevo, y un cambio solo se da por enviado si es el
  mismo que se subió.

## Pendientes

- Probar en teléfono la 1.2.383: sincronización, ajuste GPS que se mantiene, ordenar hileras e hileras
  reales.
- La app se siente «pegada a ratos»: esperar el registro de Ajustes › Registro de errores › Tiempos.
- Después de la prueba en terreno: tamaño de las marcas del mapa GPS y si se usa Mapbox.
- Por decidir: las mediciones de Plantas siguen agrupadas de mayo a abril; mantener o no el estado 08 de
  frambuesa.
- Rumbo universal: dibujar el predio propio, hileras y cuarteles con ayuda, NDVI. Al liberar la app, que
  no traiga de base predios de una empresa (hoy no se borran).

## Ramas

- `claude/lab-1.2`: rama principal de AeonCrop. Toda rama de trabajo sale de aquí y vuelve aquí.
- `claude/practical-einstein-5tag9g`: PhenoRubus, la app estable. **No tocar**: además se publica con la web.
- No tocar otras ramas existentes sin que te lo pidan.

## Trabajo con varios chats a la vez

Cada chat es una sesión con su propia copia: no ve lo de los otros hasta que se sube y se une.

| Chat | Rama | Qué hace |
|---|---|---|
| Coordinador | `claude/lab-1.2` | recibe los pedidos, encarga, revisa, une, compila el APK y publica la web; `.github/`, `release*.env`, `buildozer.spec`, `main.py` |
| App Android | `claude/app` | pantallas de la app: `ui/` |
| Datos e informes | `claude/datos` | lógica, base de datos, sincronización e informes: módulos `.py` de la raíz y `templates/` |
| Web | `claude/web` | la web: `web/`, `tools/web/`, `tools/make_web_data.py` |
| Visual y 3D | `claude/visual` | íconos, imágenes y el modelo 3D: `assets/`, `lab/`, `tools/make_*` de dibujos |
| Investigador | `claude/investigacion` | fichas de cultivos y tablas con fuentes, solo en `investigacion/`; no toca código |
| Ideas y mejoras | ninguna | conversa las ideas de la persona y propone cómo integrarlas; lo aprobado se lo pasa al coordinador; no toca archivos |
| Análisis de mis datos | ninguna | analiza en solo lectura lo que la app guarda en Drive; su memoria vive en el Drive de la persona, nunca en el repositorio |
| Comercial y difusión | ninguna | prospección comercial, competencia e Instagram; propone mejoras a «Ideas y mejoras»; lo comercial es privado y nunca va al repositorio |

**Todo pasa por el coordinador.** La persona usuaria pide el trabajo en el chat coordinador y él lo
encarga al chat que corresponde. Si la persona te pide algo directamente, avísale al coordinador
(`send_message`) antes de empezar y sigue lo que él diga. No te encargues trabajo con otros chats:
responde solo lo que el coordinador te pidió y avísale al terminar.

1. Al empezar: `git fetch origin claude/lab-1.2` y partir de ahí (o unirla a tu rama).
2. Trabaja en tu rama y en los archivos de tu área. Si necesitas uno de otra área, avísalo en tu respuesta.
3. `main.py`, `database.py` y `web/app.js` son grandes y compartidos: cambios mínimos, sin reordenar
   ni reformatear.
4. Solo el coordinador une a `claude/lab-1.2` y genera el APK. Si no te dijeron que eres el
   coordinador, no lo eres.
5. Tareas cortas: termina, prueba, sube y di qué rama quedó lista para unir.
6. Si un encargo borra o convierte datos guardados, cambia la sincronización, el respaldo, los permisos
   o la firma, publica algo o se sale de lo descrito, confírmalo antes con la persona usuaria, a
   través del coordinador.

## Subir cambios: cuidado con las compilaciones

- Un push a **cualquier** rama `claude/**` compila los APK de AeonCrop y AeonScout (y, fuera de
  `claude/lab-1.2`, también el instalador de Windows), salvo que solo cambie lo excluido en
  `.github/workflows/android.yml` (`web/`, `README.md`…).
- Por eso el **último commit de cada push lleva `[skip ci]` en el título**, también los de unión.
  Se omite solo cuando se pide un APK o publicar la web.
- Un push a `claude/lab-1.2` sin `[skip ci]` que toque `web/`, `*.py`, `templates/` y otros
  publica la web en GitHub Pages.
- La versión es automática (`SERIES` de `release.env` + número de ejecución): no se edita a mano.

## Pruebas

En un entorno virtual con `jinja2 pillow numpy pypdf pytest`, las dos mitades a la vez (unos 20 s):

```bash
pytest -q tests/test_core.py & pytest -q tests --ignore=tests/test_core.py & wait
```

- Algunas pruebas usan Node (`tests/*.mjs`, se ejecutan desde pytest).
- `test_web_pyzip` falla con «No module named 'jinja2'» si los paquetes están en `~/.local`; en un
  entorno virtual pasa.
- El mulch del modelo 3D: `node lab/frambuesa3d/prueba.mjs`.
- Las pruebas no reemplazan ver la app: si no se probó en un teléfono, dilo.

## Cómo escribir código

Vale para cada cambio nuevo; no se reescribe código que ya funciona.

- Antes de escribir, lee el código relacionado y reutiliza lo que ya existe (funciones, pantallas, estilos).
- Haz el cambio más chico que resuelva la tarea completa, incluidos las pruebas y los lugares que usan lo
  que cambias.
- No agregues funciones, opciones ni dependencias que nadie pidió.
- Corrige la causa del error, no solo el síntoma.
- Nunca recortes seguridad, validación de datos, manejo de errores, accesibilidad ni protección contra
  pérdida de datos.
- Deja una prueba chica cuando haya lógica nueva importante.
- Al terminar, di qué no se hizo o no se comprobó.
- Si tienes el skill `ponytail`, úsalo en nivel full para las tareas de código.

## Reglas del código

- **El repositorio es público.** No agregar datos personales, claves, ni planes o datos privados de una
  empresa o predio.
- **Rumbo:** la app será universal; cada persona creará su propio predio. No borrar los predios que ya
  vienen incluidos, pero lo nuevo no debe depender de un predio en particular.
- Antes de agregar un cultivo, mirar si hay una ficha en `investigacion/`.
- **Numeración de hileras:** con el norte arriba van de izquierda a derecha: la Hilera 1 es la que está
  más al oeste y el número crece hacia el este. Vale para todo mapa, plano o diseño, también al girarlo.
- **App y web van a la par.** Varios módulos existen en los dos lados (`trial_stats.py` ↔ `web/stats.js`,
  `cosecha.py` ↔ `web/cosecha.js`, `timeline.py` ↔ `web/timeline.js`…). Si cambias la lógica de uno,
  cambia el otro o avisa que quedó pendiente.
- **Base de datos:** comparte Drive con la app estable. No cambiar tablas existentes, solo agregar.
- **Generados, no editar a mano:**
  - `assets/lab/*3d.html` ← editar `lab/frambuesa3d/` y correr `sh lab/frambuesa3d/armar.sh`
  - `web/bbch.json`, `web/report.css`, `web/maps/`, `web/disenos/` ← `python tools/make_web_data.py`
- No cambiar `PACKAGE`, `DOMAIN` ni `android/debug.keystore`: los teléfonos ya no podrían actualizar
  la app y Google Drive dejaría de reconocerla.
- El mismo código compila AeonCrop y AeonScout (`app_flavor.py`): no romper ninguna de las dos.
