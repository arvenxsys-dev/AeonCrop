// Prueba de web/calculadora.js desde Python (tests/test_web_calculadora.py): devuelve lo que da
// la web para lo que recibe; las comparaciones se hacen allá, contra los casos y calculadora.py.
import fs from "node:fs";
import * as K from "../web/calculadora.js";

const inp = JSON.parse(fs.readFileSync(0, "utf-8"));
const o = (f) => { try { return { da: f() }; } catch (e) { if (!(e instanceof K.DatoInvalido)) throw e; return { mensaje: e.message }; } };
process.stdout.write(JSON.stringify({
  constantes: { MODOS: K.MODOS, UNIDADES: K.UNIDADES, ENVASES: K.ENVASES, RESULTADOS: K.RESULTADOS },
  calculos: inp.calculos.map((c) => {
    const antes = JSON.stringify(c), r = K.calcular(c);
    return { r, formatos: Object.fromEntries(K.RESULTADOS.map((k) => [k, K.formato(r[k], k === "t_ha" || k === "m2" ? 2 : 1)])),
      texto: K.texto(c), intacto: JSON.stringify(c) === antes };
  }),
  lista: K.textoLista(inp.calculos),
  numeros: inp.numeros.map((v) => o(() => K.numero(v))),
  formatos: inp.formatos.map(([v, d]) => K.formato(v, d)),
  envases: inp.envases.map((l) => o(() => K.validarEnvases(l))),
  fechas: inp.fechas.map((f) => K.texto({ ...inp.calculos[0], fecha: f })),
  conFecha: inp.conFecha.map((c) => K.texto({ ...c.entra, fecha: c.fecha })),
  malaConFecha: K.texto({ nombre: "Mala", fecha: "2026-01-05T09:03:00" }),
  ahora: K.ahora(new Date(2026, 0, 5, 9, 3, 7)),
  marco: o(() => K.plantasPorHa("3", "0,7")),
}));
