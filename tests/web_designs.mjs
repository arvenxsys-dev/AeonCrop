// Prueba de web/designs.js desde Python (tests/test_web_designs.py): guardar un diseño desde una
// pestaña abierta hace rato no debe pisar lo que otro equipo (el teléfono) guardó entretanto.
import fs from "node:fs";
globalThis.window ||= {};
globalThis.document ||= { getElementById: () => ({ textContent: "" }) };
globalThis.fetch = async () => { throw new Error("sin red"); };      // sin diseños incluidos
const DS = await import("../web/designs.js");

const [, , src, out] = process.argv;
const inp = JSON.parse(fs.readFileSync(src, "utf-8"));
const res = [];
for (const c of inp.cases) {
  // Drive simulado: un archivo por diseño, con lo que sube cada equipo
  const files = new Map([["f1", JSON.stringify(c.base)]]);
  let uploads = 0;
  const X = {
    status() {}, folder: async (n) => `dir:${n}`,
    list: async () => [...files.keys()].map((id) => ({ id, name: `${c.base.uid}.json` })),
    download: async (id) => ({ text: async () => files.get(id), json: async () => JSON.parse(files.get(id)) }),
    updateFile: async (id, blob) => { uploads++; files.set(id, await blob.text()); },
    upload: async () => { throw new Error("no debería crear otro"); },
  };
  globalThis.confirm = () => c.confirm;
  await DS.all(X);                                     // la pestaña carga los diseños (una vez por proceso)…
  const e = DS.entries()[0];
  if (c.phone) files.set("f1", JSON.stringify({ ...c.base, ...c.phone }));   // …el teléfono guarda después…
  for (const [k, v] of Object.entries(c.web)) if (v === null) delete e.d[k]; else e.d[k] = v;   // …y en la web se edita
  let result = null, error = "";
  try { result = await (c.auto ? DS.saveEntry(e, { auto: true }) : DS.saveEntry(e)); } catch (er) { error = er.message; }
  res.push({ drive: JSON.parse(files.get("f1")), local: e.d, result, error, uploads });
}
fs.writeFileSync(out, JSON.stringify(res));
