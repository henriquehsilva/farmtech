# areas.py
from typing import Iterable, Tuple
import math
import numpy as np


def _validar_positivo(*valores: float) -> None:
    """Garante que todos os valores sejam > 0."""
    for v in valores:
        if not isinstance(v, (int, float)):
            raise TypeError("Parâmetros devem ser numéricos (int/float).")
        if v <= 0:
            raise ValueError("Parâmetros devem ser positivos (> 0).")


def calcular_area_cultura1(largura: float, comprimento: float) -> float:
    """
    Cultura 1: área de retângulo.
    Fórmula: A = largura * comprimento
    """
    _validar_positivo(largura, comprimento)
    return float(largura) * float(comprimento)


def calcular_area_cultura2(raio: float) -> float:
    """
    Cultura 2: área de círculo.
    Fórmula: A = π * r^2
    """
    _validar_positivo(raio)
    return math.pi * float(raio) ** 2


def calcular_areas_cultura1(pares_largura_comprimento: Iterable[Tuple[float, float]]) -> np.ndarray:
    """
    Calcula áreas (retângulo) para vários lotes e retorna um vetor (NumPy).
    """
    areas = [calcular_area_cultura1(l, c) for (l, c) in pares_largura_comprimento]
    return np.array(areas, dtype=float)


def calcular_areas_cultura2(radios: Iterable[float]) -> np.ndarray:
    """
    Calcula áreas (círculo) para vários lotes e retorna um vetor (NumPy).
    """
    areas = [calcular_area_cultura2(r) for r in radios]
    return np.array(areas, dtype=float)
