# AeonCrop · guía para los chats de Claude

App Android de cuaderno de campo (Python + Kivy/KivyMD, funciona sin conexión) más una versión web
(JavaScript, `web/`). Detalle en `README.md`; ideas pendientes en `IDEAS.md`.
Todo en español: interfaz, comentarios, commits y respuestas a quien usa la app.

## Ramas

- `claude/lab-1.2`: rama principal de AeonCrop. Toda rama de trabajo sale de aquí y vuelve aquí.
- `claude/practical-einstein-5tag9g`: PhenoRubus, la app estable. **No tocar**: además se publica con la web.
- No tocar otras ramas existentes sin que te lo pidan.

## Trabajo con varios chats a la vez

Cada chat es una sesión con su propia copia: no ve lo de los otros hasta que se sube y se une.

| Chat | Rama sugerida | Archivos |
|---|---|---|
| Coordinador | `claude/lab-1.2` | une ramas, `.github/`, `release*.env`, `buildozer.spec`, `main.py` |
| App Android | `claude/app` | `ui/` |
| Datos e informes | `claude/datos` | módulos `.py` de la raíz, `templates/` |
| Web | `claude/web` | `web/`, `tools/web/`, `tools/make_web_data.py` |
| Visual y 3D | `claude/visual` | `assets/`, `lab/`, `tools/make_*` de dibujos |
| Investigador | `claude/investigacion` | solo `investigacion/` (fichas `.md` y tablas `.csv` con fuentes); no toca código |
| Ideas y mejoras | ninguna | no toca archivos: conversa cada idea, propone cómo integrarla y la encarga al chat que corresponde |
| Análisis de mis datos | ninguna | no toca el repositorio: analiza en solo lectura lo que la app guarda en Drive; su memoria vive en el Drive de la persona, nunca aquí |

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
6. Los encargos del chat «Ideas y mejoras» llegan cuando la persona usuaria ya aprobó la idea en ese
   chat: son tareas normales del área. Confirma antes con la persona usuaria si el encargo borra o
   convierte datos guardados, cambia la sincronización, el respaldo, los permisos o la firma, publica
   algo o se sale de lo descrito.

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
