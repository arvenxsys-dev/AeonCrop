// AeonCrop Web · Calculadora de rendimiento (= calculadora.py): cuánta fruta hay por planta o
// por superficie a partir de una pesada, con descuento del envase, o de frutos contados.
// Las fórmulas y los campos de un cálculo están explicados en calculadora.py; los casos de
// prueba son comunes (tests/calculadora_casos.json).
// La tara de envases y bandejas, el historial de consultas y las plantas/ha quedan solo en este
// navegador. Una consulta guardada es el cálculo más «fecha» (hora local, «2026-12-28T16:37:05»)
// y «resultados» (los RESULTADOS de ese momento).

export const MODOS = { planta: "Por planta", superficie: "Por superficie" };
export const UNIDADES = { g: 1, kg: 1000 };
export const ENVASES = [                      // valores iniciales; la persona edita su lista
  { nombre: "Sin envase", tara: 0 },
  { nombre: "Bandejón amarillo", tara: 730 },
  { nombre: "Clamshell sushi", tara: 28 },
  { nombre: "Bandeja pollo", tara: 37.6 },
  { nombre: "Bandeja negra", tara: 35.4 },
];
export const RESULTADOS = ["bruto_g", "descuento_g", "neto_g", "g_planta", "plantas_ha", "m2", "g_m2", "kg_ha", "t_ha"];

// Dato que falta o no sirve; el texto es el mensaje para la persona.
export class DatoInvalido extends Error {}

// ------------------------------------------------------------------ números
export const vacio = (v) => v == null || (typeof v === "string" && !v.trim());
const limpio = (s) => String(s || "").trim().split(/\s+/).join(" ");

// «8,63», «8.63», «1.845,5». Vacío: null. «1.845» es ambiguo: se pide aclarar.
export function numero(v, nombre = "El dato") {
  if (vacio(v)) return null;
  let n;
  if (typeof v === "number") n = v;
  else {
    let s = String(v).replace(/\s/g, "").replaceAll("−", "-");
    if (/^-?[1-9]\d{0,2}\.\d{3}$/.test(s)) {
      throw new DatoInvalido(`${nombre}: escribe ${s.replace(".", "")} o ${s.replace(".", ",")}, sin punto`);
    }
    if (/^-?[1-9]\d{0,2}(\.\d{3})+(,\d*)?$/.test(s)) s = s.replaceAll(".", "");
    s = s.replaceAll(",", ".");
    if (!/^-?([0-9]+\.?[0-9]*|\.[0-9]+)$/.test(s)) throw new DatoInvalido(`${nombre}: no es un número`);
    n = Number(s);
  }
  if (!Number.isFinite(n)) throw new DatoInvalido(`${nombre}: no es un número`);
  return n;
}

function positivo(v, nombre, entero = false) {
  const n = numero(v, nombre);
  if (n === null) throw new DatoInvalido(`${nombre}: falta el dato`);
  if (n <= 0) throw new DatoInvalido(`${nombre}: debe ser mayor que 0`);
  if (entero && !Number.isInteger(n)) throw new DatoInvalido(`${nombre}: debe ser un número entero`);
  return n;
}

// Formato chileno, sin ceros de más: 4761.905 → «4.761,9»; 4000 → «4.000».
export function formato(v, decimales = 1) {
  if (v == null) return "—";
  // toFixed pasa a «1e+21» con números enormes; ahí ya no hay decimales
  const [ent, dec = ""] = (Math.abs(v) >= 1e21 ? BigInt(v).toString() : v.toFixed(decimales)).split(".");
  const d = dec.replace(/0+$/, "");
  return ent.replace(/\B(?=(\d{3})+$)/g, ".") + (d ? `,${d}` : "");
}

// ------------------------------------------------------------------ envases
export function validarEnvase(e) {
  const nombre = limpio(e.nombre);
  if (!nombre) throw new DatoInvalido("El envase necesita un nombre");
  const tara = numero(e.tara, `Tara de ${nombre}`);
  if (tara === null) throw new DatoInvalido(`Tara de ${nombre}: falta el dato`);
  if (tara < 0) throw new DatoInvalido(`Tara de ${nombre}: no puede ser negativa`);
  return { nombre, tara };
}

export function validarEnvases(lista) {
  const vistos = new Set();
  return lista.map((x) => {
    const e = validarEnvase(x), k = e.nombre.toLowerCase();
    if (vistos.has(k)) throw new DatoInvalido(`Ya hay un envase «${e.nombre}»`);
    vistos.add(k);
    return e;
  });
}

// ------------------------------------------------------------------ cálculos
export const plantasPorHa = (entreHileras, entrePlantas) =>
  10000 / (positivo(entreHileras, "Metros entre hileras") * positivo(entrePlantas, "Metros entre plantas"));

export function pesoNeto(c) {
  if (vacio(c.bruto)) {
    if (vacio(c.frutos) && vacio(c.peso_fruto)) throw new DatoInvalido("Falta el peso, o los frutos contados y su peso");
    return { neto_g: positivo(c.frutos, "Frutos contados", true) * positivo(c.peso_fruto, "Peso por fruto") };
  }
  const unidad = c.unidad || "g";
  if (!Object.hasOwn(UNIDADES, unidad)) throw new DatoInvalido("El peso va en g o kg");
  const bruto = positivo(c.bruto, "Peso") * UNIDADES[unidad];
  let descuento = 0;
  if (c.envase) {
    const { tara } = validarEnvase(c.envase);
    if (tara) descuento = (vacio(c.envases) ? 1 : positivo(c.envases, "Cantidad de envases", true)) * tara;
  }
  if (descuento >= bruto) {
    throw new DatoInvalido(`El descuento de envases (${formato(descuento)} g) es igual o mayor que el peso (${formato(bruto)} g)`);
  }
  return { bruto_g: bruto, descuento_g: descuento, neto_g: bruto - descuento };
}

const sinResultados = () => Object.fromEntries(RESULTADOS.map((k) => [k, null]));

// Todos los RESULTADOS (null los que no corresponden), más «ok» y «mensaje».
export function calcular(c) {
  const r = { ...sinResultados(), ok: true, mensaje: "" };
  try {
    if (!Object.hasOwn(MODOS, c.modo ?? "")) throw new DatoInvalido("Elige por planta o por superficie");
    Object.assign(r, pesoNeto(c));
    if (c.modo === "planta") {
      r.g_planta = r.neto_g / positivo(c.plantas, "Número de plantas", true);
      if (!vacio(c.plantas_ha)) r.plantas_ha = positivo(c.plantas_ha, "Plantas por hectárea");
      else {
        // un dato del marco malo se avisa aunque el otro todavía falte
        if (!vacio(c.entre_hileras)) positivo(c.entre_hileras, "Metros entre hileras");
        if (!vacio(c.entre_plantas)) positivo(c.entre_plantas, "Metros entre plantas");
        if (!vacio(c.entre_hileras) && !vacio(c.entre_plantas)) r.plantas_ha = plantasPorHa(c.entre_hileras, c.entre_plantas);
      }
      if (r.plantas_ha === null) r.mensaje = "Para kg/ha faltan las plantas por hectárea o el marco";
      else r.kg_ha = r.g_planta / 1000 * r.plantas_ha;
    } else {
      r.m2 = positivo(c.largo, "Largo recogido") * positivo(c.ancho, "Ancho entre hileras");
      r.g_m2 = r.neto_g / r.m2;
      r.kg_ha = r.g_m2 * 10;
    }
    if (r.kg_ha !== null) r.t_ha = r.kg_ha / 1000;
  } catch (e) {
    if (!(e instanceof DatoInvalido)) throw e;
    return { ...sinResultados(), ok: false, mensaje: e.message };
  }
  return r;
}

// ------------------------------------------------------------------ texto para copiar
// «2026-12-28T16:37:05» → «28-12-2026 16:37»; vacío si no hay fecha o no sirve.
export function fechaTexto(f) {
  const m = /^(\d{4})-(\d\d)-(\d\d)T(\d\d):(\d\d)/.exec(typeof f === "string" ? f : "");
  return m ? `${m[3]}-${m[2]}-${m[1]} ${m[4]}:${m[5]}` : "";
}
export function ahora(d = new Date()) {
  const p = (n) => String(n).padStart(2, "0");
  return `${d.getFullYear()}-${p(d.getMonth() + 1)}-${p(d.getDate())}T${p(d.getHours())}:${p(d.getMinutes())}:${p(d.getSeconds())}`;
}

export function texto(c) {
  const r = calcular(c), fecha = fechaTexto(c.fecha);
  const out = [limpio(c.nombre) || "Cálculo"];
  if (fecha) out.push(fecha);
  if (!r.ok) return [...out, `Sin resultado. ${r.mensaje}`].join("\n");
  out[0] += ` · ${MODOS[c.modo]}`;
  let neto = `Peso neto: ${formato(r.neto_g)} g`;
  if (r.bruto_g === null) neto += ` (${formato(numero(c.frutos))} frutos × ${formato(numero(c.peso_fruto), 2)} g)`;
  else if (r.descuento_g) {
    const e = validarEnvase(c.envase), n = vacio(c.envases) ? 1 : numero(c.envases);
    neto += ` (bruto ${formato(r.bruto_g)} g − ${formato(n)} × ${e.nombre} de ${formato(e.tara, 2)} g)`;
  }
  out.push(neto);
  if (c.modo === "planta") {
    out.push(`Plantas: ${formato(numero(c.plantas))}${r.plantas_ha !== null ? ` · ${formato(r.plantas_ha)} plantas/ha` : ""}`,
      `${formato(r.g_planta)} g/planta`);
  } else {
    out.push(`Superficie: ${formato(r.m2, 2)} m² (${formato(numero(c.largo), 2)} m × ${formato(numero(c.ancho), 2)} m)`,
      `${formato(r.g_m2)} g/m²`);
  }
  if (r.kg_ha !== null) out.push(`${formato(r.kg_ha)} kg/ha`, `${formato(r.t_ha, 2)} t/ha`);
  return out.join("\n");
}
export const textoLista = (calculos) => calculos.map(texto).join("\n\n");

// ------------------------------------------------------------------ lo guardado (solo este navegador)
const CLAVES = { lista: "ac_calc_lista", envases: "ac_calc_envases", plantas: "ac_calc_plantas_ha" };
const memoria = {};                            // si el navegador no deja guardar, vale hasta recargar
function leer(k) {
  if (k in memoria) return memoria[k];
  try { return JSON.parse(localStorage.getItem(CLAVES[k])); } catch { return null; }
}
function guardar(k, v) {
  try { localStorage.setItem(CLAVES[k], JSON.stringify(v)); delete memoria[k]; return true; } catch { memoria[k] = v; return false; }
}
const NO_GUARDA = "Este navegador no deja guardar: se pierde al cerrar o recargar la página.";
const esObjeto = (x) => x && typeof x === "object" && !Array.isArray(x);
const leerLista = () => { const l = leer("lista"); return Array.isArray(l) ? l.filter(esObjeto) : []; };
function leerEnvases() {
  const l = leer("envases");
  try { if (Array.isArray(l) && l.length) return validarEnvases(l.filter(esObjeto)); } catch { /* dañada: la inicial */ }
  return ENVASES;
}

// ------------------------------------------------------------------ pantalla
const $ = (id) => document.getElementById(id);
const CAMPOS = ["nombre", "bruto", "unidad", "envases", "frutos", "peso_fruto", "plantas", "plantas_ha", "entre_hileras",
  "entre_plantas", "largo", "ancho"];
let modo = "planta", contar = false, marco = false;
let envases = ENVASES;
let anterior = null;                           // envase de una consulta reusada que ya no está igual en la lista

// Los nombres que escribe la persona van siempre como texto, nunca como HTML.
function el(tag, props = {}, ...hijos) {
  const n = Object.assign(document.createElement(tag), props);
  n.append(...hijos);
  return n;
}

export function init() {
  document.querySelectorAll(".calcopen").forEach((b) => (b.onclick = abrir));
  $("caclose").onclick = () => $("cadlg").close();
  document.querySelectorAll("#camodo button").forEach((b) => (b.onclick = () => { modo = b.dataset.modo; mostrar(); }));
  $("cacontar").onchange = (e) => { contar = e.target.checked; mostrar(); };
  $("camarco").onchange = (e) => { marco = e.target.checked; recordarPlantas(); mostrar(); };
  $("caform").oninput = (e) => {
    if (["ca_plantas_ha", "ca_entre_hileras", "ca_entre_plantas"].includes(e.target.id)) recordarPlantas();
    resultado();
  };
  $("casave").onclick = agregar;
  $("cacopyall").onclick = () => copiar(textoLista(leerLista()), "Historial copiado.");
  $("caenvedit").onclick = () => { if ($("caenvbox").hidden) editarEnvases(); else $("caenvbox").hidden = true; };
  $("caenvadd").onclick = () => filaEnvase({ nombre: "", tara: "" }).querySelector("input").focus();
  $("caenvcancel").onclick = () => { $("caenvbox").hidden = true; };
  $("caenvsave").onclick = guardarEnvases;
  const p = leer("plantas");
  if (esObjeto(p)) {
    for (const k of ["plantas_ha", "entre_hileras", "entre_plantas"]) $(`ca_${k}`).value = p[k] ?? "";
    marco = $("camarco").checked = !!p.marco;
  }
}

function abrir() {
  envases = leerEnvases();
  llenarEnvases($("ca_envase").value);
  mostrar();
  lista();
  $("camsg").textContent = "";
  $("cadlg").showModal();
}

function llenarEnvases(nombre) {
  const sel = $("ca_envase");
  const opcion = (e, value, nota = "") => el("option", { value, textContent: e.tara ? `${e.nombre} (${formato(e.tara, 2)} g${nota})` : e.nombre });
  sel.replaceChildren(...envases.map((e) => opcion(e, e.nombre)), ...(anterior ? [opcion(anterior, ANTERIOR, ", del historial")] : []));
  sel.value = nombre;
  if (sel.selectedIndex < 0) sel.value = envases[0].nombre;
}
const ANTERIOR = "\n";                         // ningún nombre de envase puede ser un salto de línea
const envaseElegido = () => ($("ca_envase").value === ANTERIOR ? anterior : envases.find((e) => e.nombre === $("ca_envase").value));

function mostrar() {
  document.querySelectorAll("#camodo button").forEach((b) => {
    b.classList.toggle("on", b.dataset.modo === modo);
    b.setAttribute("aria-pressed", b.dataset.modo === modo);
  });
  $("capesado").hidden = contar;
  $("cacontado").hidden = !contar;
  $("caenvedit").hidden = contar;
  if (contar) $("caenvbox").hidden = true;
  $("caplanta").hidden = modo !== "planta";
  $("casuperficie").hidden = modo !== "superficie";
  $("caph").hidden = marco;
  $("cadist").hidden = !marco;
  resultado();
}

// El cálculo de la pantalla: solo los datos a la vista, como se digitaron.
function formulario() {
  const v = Object.fromEntries(CAMPOS.map((k) => [k, $(`ca_${k}`).value.trim()]));
  const c = { nombre: v.nombre, modo };
  if (contar) Object.assign(c, { frutos: v.frutos, peso_fruto: v.peso_fruto });
  else {
    const envase = envaseElegido();
    Object.assign(c, { bruto: v.bruto, unidad: v.unidad, envase: envase ? { ...envase } : null, envases: v.envases });
  }
  if (modo === "planta") {
    c.plantas = v.plantas;
    Object.assign(c, marco ? { entre_hileras: v.entre_hileras, entre_plantas: v.entre_plantas } : { plantas_ha: v.plantas_ha });
  } else Object.assign(c, { largo: v.largo, ancho: v.ancho });
  return c;
}

// Se recuerda el último valor que sirve (no uno a medio escribir o malo).
function recordarPlantas() {
  const p = { marco, plantas_ha: $("ca_plantas_ha").value, entre_hileras: $("ca_entre_hileras").value, entre_plantas: $("ca_entre_plantas").value };
  try {
    if (marco) plantasPorHa(p.entre_hileras, p.entre_plantas); else positivo(p.plantas_ha, "");
  } catch { return; }
  guardar("plantas", p);
}

function resultado() {
  const r = calcular(formulario());
  const cuadro = (v, d, t, big) => el("div", { className: big ? "big" : "" }, el("b", { textContent: formato(v, d) }), el("span", { textContent: t }));
  $("caresult").replaceChildren(...(!r.ok ? [] : [
    cuadro(r.neto_g, 1, "g · peso neto"),
    modo === "planta" ? cuadro(r.g_planta, 1, "g/planta") : cuadro(r.g_m2, 1, "g/m²"),
    ...(modo === "planta" && marco && r.plantas_ha !== null ? [cuadro(r.plantas_ha, 1, "plantas/ha")] : []),
    ...(r.kg_ha !== null ? [cuadro(r.kg_ha, 1, "kg/ha", true), cuadro(r.t_ha, 2, "t/ha", true)] : []),
  ]));
  $("caaviso").textContent = r.mensaje;
  $("casave").disabled = !r.ok;
}

function agregar() {
  const c = formulario();
  const r = calcular(c);
  if (!r.ok) return;
  Object.assign(c, { fecha: ahora(), resultados: Object.fromEntries(RESULTADOS.map((k) => [k, r[k]])) });
  const ok = guardar("lista", [{ id: `${Date.now()}-${Math.random().toString(36).slice(2, 8)}`, ...c }, ...leerLista()]);
  for (const k of ["nombre", "bruto", "frutos", "plantas"]) $(`ca_${k}`).value = "";       // lo que cambia en cada pesada
  resultado();
  lista();
  $("camsg").textContent = ok ? "Guardado en el historial." : NO_GUARDA;
}

function lista() {
  const l = leerLista();
  $("cacopyall").hidden = !l.length;
  $("calist").replaceChildren(...(l.length ? l.map((c) => {
    const fecha = fechaTexto(c.fecha);
    const [titulo, ...datos] = texto({ ...c, fecha: "" }).split("\n");
    return el("div", { className: "caitem" },
      el("div", { className: "grow" }, el("b", { textContent: titulo }), el("div", { className: "small", textContent: fecha }), el("div", { className: "muted small", textContent: datos.join(" · ") })),
      el("button", { className: "ghost", textContent: "Copiar", onclick: () => copiar(texto(c), "Consulta copiada.") }),
      el("button", { className: "ghost", textContent: "Usar de nuevo", onclick: () => usar(c) }),
      el("button", { className: "ghost", textContent: "Borrar", onclick: () => borrar(c, titulo) }));
  }) : [el("p", { className: "muted small", textContent: "Sin consultas guardadas todavía." })]));
}

// Pone los datos de una consulta en la calculadora; la consulta guardada no cambia.
function usar(c) {
  modo = Object.hasOwn(MODOS, c.modo ?? "") ? c.modo : "planta";
  contar = $("cacontar").checked = vacio(c.bruto);
  marco = $("camarco").checked = modo === "planta" ? vacio(c.plantas_ha) && !(vacio(c.entre_hileras) && vacio(c.entre_plantas)) : marco;
  for (const k of CAMPOS) if (k in c) $(`ca_${k}`).value = c[k] ?? "";
  if (!contar) {
    const e = c.envase, igual = !e || envases.some((x) => x.nombre === e.nombre && x.tara === e.tara);
    anterior = igual ? null : { ...e };        // con la tara de entonces, para que dé lo mismo
    llenarEnvases(!e ? envases[0].nombre : igual ? e.nombre : ANTERIOR);
  }
  mostrar();
  $("cadlg").scrollTop = 0;
  $("camsg").textContent = "";
}

function borrar(c, titulo) {
  if (!confirm(`¿Borrar «${titulo}»?`)) return;
  const ok = guardar("lista", leerLista().filter((x) => x.id !== c.id));
  lista();
  $("camsg").textContent = ok ? "Consulta borrada." : NO_GUARDA;
}

async function copiar(t, listo) {
  let ok = false;
  try { await navigator.clipboard.writeText(t); ok = true; } catch {
    // sin permiso o navegador antiguo: el área va dentro del diálogo, que es lo único activo
    const a = el("textarea", { value: t, className: "cacopy" });
    $("cadlg").append(a);
    a.select();
    try { ok = document.execCommand("copy"); } catch { /* no se puede */ }
    a.remove();
  }
  $("camsg").textContent = ok ? listo : "Este navegador no deja copiar.";
}

// ------------------------------------------------------------------ editar envases
// «Sin envase» queda siempre primero y no se edita: es la opción de no descontar nada.
function editarEnvases() {
  $("caenvrows").replaceChildren();
  envases.filter((e) => e.nombre !== ENVASES[0].nombre).forEach(filaEnvase);
  $("caenvmsg").textContent = "";
  $("caenvbox").hidden = false;
  $("caenvbox").scrollIntoView({ block: "nearest" });
}

function filaEnvase(e) {
  const fila = el("div", { className: "caenvrow" },
    el("input", { value: e.nombre, placeholder: "Nombre", ariaLabel: "Nombre del envase" }),
    el("input", { value: String(e.tara).replace(".", ","), placeholder: "Tara (g)", ariaLabel: "Tara en gramos", inputMode: "decimal" }),
    el("button", { className: "ghost", textContent: "✕", title: "Quitar", ariaLabel: "Quitar envase", onclick: () => fila.remove() }));
  $("caenvrows").append(fila);
  return fila;
}

function guardarEnvases() {
  const filas = [...$("caenvrows").children].map((f) => {
    const [nombre, tara] = f.querySelectorAll("input");
    return { nombre: nombre.value, tara: tara.value };
  });
  try { envases = validarEnvases([ENVASES[0], ...filas]); } catch (e) {
    if (!(e instanceof DatoInvalido)) throw e;
    $("caenvmsg").textContent = e.message;
    return;
  }
  const ok = guardar("envases", envases);
  llenarEnvases($("ca_envase").value);
  $("caenvbox").hidden = true;
  $("camsg").textContent = ok ? "Tara de envases y bandejas guardada." : NO_GUARDA;
  resultado();
}
