"""Calculadora de rendimiento: los casos (tests/calculadora_casos.json) son los mismos de la web."""
import copy
import json
import os

import pytest

import calculadora as C

with open(os.path.join(os.path.dirname(__file__), "calculadora_casos.json"), encoding="utf-8") as fh:
    CASOS = json.load(fh)


@pytest.mark.parametrize("caso", CASOS["calculos"], ids=lambda c: c["caso"])
def test_calculos(caso):
    entra = copy.deepcopy(caso["entra"])
    r = C.calcular(entra)
    assert r["mensaje"] == caso.get("mensaje", "")
    assert r["ok"] == ("da" in caso)
    for k, v in caso.get("da", {}).items():
        assert C.formato(r[k], 2 if k in ("t_ha", "m2") else 1) == v, k
    if not r["ok"]:
        assert all(r[k] is None for k in C.RESULTADOS)
    if "texto" in caso:
        assert C.texto(entra) == caso["texto"]
    C.texto(entra)                     # ningún caso rompe el texto
    assert entra == caso["entra"]      # no cambia lo que se guarda


def test_kg_y_g_dan_exactamente_lo_mismo():
    kg, g = (C.calcular(c["entra"]) for c in CASOS["calculos"][:2])
    assert kg == g


def test_plantas_por_ha():
    assert C.formato(C.plantas_por_ha("3", "0,7")) == "4.761,9"
    with pytest.raises(C.DatoInvalido):
        C.plantas_por_ha("3", 0)


@pytest.mark.parametrize("entra,da", CASOS["numeros"])
def test_numeros(entra, da):
    assert C.numero(entra) == da


@pytest.mark.parametrize("entra", CASOS["numeros_malos"] + [float("nan"), float("inf"), True])
def test_numeros_malos(entra):
    with pytest.raises(C.DatoInvalido):
        C.numero(entra)


@pytest.mark.parametrize("v,dec,da", CASOS["formatos"])
def test_formatos(v, dec, da):
    assert C.formato(v, dec) == da


def test_envases():
    assert C.validar_envases(C.ENVASES) == C.ENVASES
    assert C.validar_envases([{"nombre": "  Caja  roja ", "tara": "37,6"}]) == [{"nombre": "Caja roja", "tara": 37.6}]
    for m in CASOS["envases_malos"]:
        with pytest.raises(C.DatoInvalido) as e:
            C.validar_envases(m["entra"])
        assert str(e.value) == m["mensaje"]


def test_texto_de_la_lista():
    a, b = CASOS["calculos"][0], CASOS["calculos"][7]
    assert C.texto_lista([a["entra"], b["entra"]]) == a["texto"] + "\n\n" + b["texto"]
    assert C.texto_lista([]) == ""
