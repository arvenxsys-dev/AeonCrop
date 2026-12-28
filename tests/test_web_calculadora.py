"""web/calculadora.js da lo mismo que calculadora.py y que los casos comunes (tests/calculadora_casos.json)."""
import json
import os
import shutil
import subprocess

import pytest

import calculadora as C

NODE = shutil.which("node")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
pytestmark = pytest.mark.skipif(NODE is None, reason="sin Node.js")

with open(os.path.join(ROOT, "tests", "calculadora_casos.json"), encoding="utf-8") as fh:
    CASOS = json.load(fh)
ENTRAN = [c["entra"] for c in CASOS["calculos"]]
NUMEROS = [n for n, _ in CASOS["numeros"]] + CASOS["numeros_malos"] + ["−5", "-1.234,5", "9" * 400, ".", "-", 0]
FORMATOS = [f[:2] for f in CASOS["formatos"]] + [[2.5, 0], [0.05, 1], [1.005, 2], [999.95, 1], [1e21, 1], [1.5e25, 2], [-1234.5, 1]]
ENVASES = [m["entra"] for m in CASOS["envases_malos"]] + [C.ENVASES, [{"nombre": "  Caja  roja ", "tara": "37,6"}], []]


def _py(f, *a):
    try:
        return {"da": f(*a)}
    except C.DatoInvalido as e:
        return {"mensaje": str(e)}


@pytest.fixture(scope="module")
def web():
    data = {"calculos": ENTRAN, "numeros": NUMEROS, "formatos": FORMATOS, "envases": ENVASES}
    p = subprocess.run([NODE, os.path.join(ROOT, "tests", "web_calculadora.mjs")], input=json.dumps(data),
                       capture_output=True, check=True, cwd=ROOT, encoding="utf-8")
    return json.loads(p.stdout)


def test_constantes(web):
    k = web["constantes"]
    assert k["MODOS"] == C.MODOS and k["UNIDADES"] == C.UNIDADES and k["ENVASES"] == C.ENVASES
    assert k["RESULTADOS"] == list(C.RESULTADOS)


@pytest.mark.parametrize("i", range(len(ENTRAN)), ids=[c["caso"] for c in CASOS["calculos"]])
def test_calculos(web, i):
    caso, js = CASOS["calculos"][i], web["calculos"][i]
    assert js["r"]["mensaje"] == caso.get("mensaje", "") and js["r"]["ok"] == ("da" in caso)
    for k, v in caso.get("da", {}).items():
        assert js["formatos"][k] == v, k
    if "texto" in caso:
        assert js["texto"] == caso["texto"]
    assert js["r"] == C.calcular(caso["entra"]) and js["texto"] == C.texto(caso["entra"])
    assert js["intacto"]


def test_numeros_formatos_envases_y_lista(web):
    assert web["numeros"] == [_py(C.numero, v) for v in NUMEROS]
    assert web["formatos"] == [C.formato(v, d) for v, d in FORMATOS]
    assert web["formatos"][:len(CASOS["formatos"])] == [f[2] for f in CASOS["formatos"]]
    assert web["envases"] == [_py(C.validar_envases, e) for e in ENVASES]
    assert web["lista"] == C.texto_lista(ENTRAN)
    assert web["marco"] == {"da": C.plantas_por_ha("3", "0,7")}
