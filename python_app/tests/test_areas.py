# tests/test_areas.py
import math
import numpy as np
import pytest

from areas import (
    calcular_area_cultura1,
    calcular_area_cultura2,
    calcular_areas_cultura1,
    calcular_areas_cultura2,
)


# --------- Testes unitários básicos ---------

@pytest.mark.parametrize(
    "largura, comprimento, esperado",
    [
        (10, 20, 200.0),
        (3.5, 2, 7.0),
        (0.1, 0.2, 0.02),
    ],
)
def test_calcular_area_cultura1_basico(largura, comprimento, esperado):
    assert calcular_area_cultura1(largura, comprimento) == pytest.approx(esperado, rel=1e-9)


@pytest.mark.parametrize(
    "raio, esperado",
    [
        (1, math.pi),
        (2.5, math.pi * 2.5**2),
        (0.3, math.pi * 0.3**2),
    ],
)
def test_calcular_area_cultura2_basico(raio, esperado):
    assert calcular_area_cultura2(raio) == pytest.approx(esperado, rel=1e-9)


# --------- Testes de erro/validação ---------

@pytest.mark.parametrize("largura, comprimento", [(-1, 2), (2, -1), (0, 5)])
def test_calcular_area_cultura1_valida_positivo(largura, comprimento):
    with pytest.raises(ValueError):
        calcular_area_cultura1(largura, comprimento)


@pytest.mark.parametrize("raio", [-1, 0])
def test_calcular_area_cultura2_valida_positivo(raio):
    with pytest.raises(ValueError):
        calcular_area_cultura2(raio)


@pytest.mark.parametrize("val", ["3", None, object()])
def test_tipos_invalidos(val):
    with pytest.raises((TypeError, ValueError)):
        calcular_area_cultura2(val)  # suficiente para cobrir tipo inválido


# --------- Testes vetoriais (dados simulados) ---------

def test_calcular_areas_cultura1_vetores():
    # dados simulados: (largura, comprimento)
    lotes = [(10, 20), (3, 4), (5.5, 2)]
    esperado = np.array([200.0, 12.0, 11.0], dtype=float)
    resultado = calcular_areas_cultura1(lotes)
    assert isinstance(resultado, np.ndarray)
    assert np.allclose(resultado, esperado, rtol=1e-12)


def test_calcular_areas_cultura2_vetores():
    # dados simulados: raios
    radios = [1.0, 2.0, 3.5]
    esperado = np.array([math.pi*1**2, math.pi*2**2, math.pi*3.5**2], dtype=float)
    resultado = calcular_areas_cultura2(radios)
    assert isinstance(resultado, np.ndarray)
    assert np.allclose(resultado, esperado, rtol=1e-12)
