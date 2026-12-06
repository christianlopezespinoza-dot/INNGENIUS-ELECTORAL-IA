"""Tests de la derivada fraccionaria (lámina de LiNeΔX).

Valores verificados a mano, estilo Fuenlabrada:
- f(x) = x^2/2: D^0 f = f, D^1 f = x, D^2 f = 1.
- D^0.5 f(1) = 1/Gamma(2.5) = 0.7522527781, D^0.5 f(2) = 2^1.5/Gamma(2.5).
- sin(x): D^0 = sin, D^1 = cos, D^0.5 sin(1) = 0.8460567867 (serie, 25 términos).
"""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from graficas_micromathematics import (
    derivada_fraccionaria_seno,
    derivada_fraccionaria_xp,
)


def _f_medio(x, alpha):
    return derivada_fraccionaria_xp(x, alpha, 2) / 2


def test_alpha_cero_recupera_f():
    assert abs(_f_medio(2.0, 0) - 2.0) < 1e-12


def test_alpha_uno_es_derivada_ordinaria():
    assert abs(_f_medio(2.0, 1) - 2.0) < 1e-12


def test_alpha_dos_es_segunda_derivada():
    assert abs(_f_medio(2.0, 2) - 1.0) < 1e-12


def test_alpha_medio_valores_exactos():
    assert abs(_f_medio(1.0, 0.5) - 1 / math.gamma(2.5)) < 1e-12
    assert abs(_f_medio(2.0, 0.5) - 2**1.5 / math.gamma(2.5)) < 1e-12


def test_seno_alpha_cero_y_uno():
    assert abs(derivada_fraccionaria_seno(1.0, 0) - math.sin(1.0)) < 1e-9
    assert abs(derivada_fraccionaria_seno(1.0, 1) - math.cos(1.0)) < 1e-9


def test_seno_alpha_medio_en_uno():
    assert abs(derivada_fraccionaria_seno(1.0, 0.5) - 0.8460567867) < 1e-9


def test_rechaza_valores_fuera_de_rango():
    for llamada in (
        lambda: derivada_fraccionaria_xp(-1.0, 0.5, 2),
        lambda: derivada_fraccionaria_xp(1.0, -0.5, 2),
        lambda: derivada_fraccionaria_xp(1.0, 3.0, 2),
        lambda: derivada_fraccionaria_seno(-1.0, 0.5),
        lambda: derivada_fraccionaria_seno(1.0, 3.0),
    ):
        try:
            llamada()
        except ValueError:
            continue
        raise AssertionError("Se esperaba ValueError y no se lanzó")
