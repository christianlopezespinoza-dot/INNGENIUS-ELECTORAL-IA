"""Tests del Caso L — Tabla histórica corregida y seno con leyenda correcta.

Valores verificados a mano con las fórmulas de Γ:
  Lacroix: D^0.5 x = 2*sqrt(x)/sqrt(pi); en x=1 da 1.128379167.
  Liouville exp: D^0.5 e^(2x) en x=1 = sqrt(2)*e^2 = 10.449703348.
  Liouville x^-2: nu=1 da -2, nu=2 da 6, nu=0.5 da 1.329340388*i.
  Cauchy: I^1 (x^2/2) en x=2 = 4/3; I^2 = 2/3; I^0.5 = 1.702153730.
  Seno en x=0: alpha=0 y 0.5 dan 0; alpha=1 da 1. En x=pi/2:
  alpha=0 da 1, alpha=0.5 da 0.619792030, alpha=1 da 0.
"""
import math
import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from graficas_micromathematics import integral_simpson, intervalo
from tabla_historica_corregida import (
    TABLA_CORREGIDA,
    cauchy_integral_simpson,
    cauchy_integral_x2_medio,
    diferencia_fase_rl_seno_cero,
    lacroix_potencia,
    laurent_potencia,
    liouville_exponencial,
    liouville_potencia_negativa,
    seno_fase,
    seno_rl,
)


def test_lacroix_medio_de_x():
    assert lacroix_potencia(1.0, 1, 0.5) == pytest.approx(1.128379167, abs=1e-9)
    assert lacroix_potencia(4.0, 1, 0.5) == pytest.approx(2.256758334, abs=1e-9)
    assert lacroix_potencia(1.0, 2, 0.5) / 2 == pytest.approx(0.752252778, abs=1e-9)


def test_lacroix_controles_enteros():
    # nu=0 recupera x^m; nu=1 da m*x^(m-1); nu=2 con m=2 da 2.
    assert lacroix_potencia(2.0, 2, 0) == pytest.approx(4.0)
    assert lacroix_potencia(2.0, 2, 1) == pytest.approx(4.0)
    assert lacroix_potencia(2.0, 2, 2) == pytest.approx(2.0)
    assert laurent_potencia(1.0, 1, 0.5) == pytest.approx(1.128379167, abs=1e-9)


def test_liouville_exponencial():
    assert liouville_exponencial(1.0, 1.0, 0.5) == pytest.approx(math.e, abs=1e-9)
    assert liouville_exponencial(2.0, 1.0, 0.5) == pytest.approx(10.449703348, abs=1e-9)
    assert liouville_exponencial(2.0, 1.0, 0.0) == pytest.approx(math.exp(2.0))
    assert liouville_exponencial(2.0, 1.0, 1.0) == pytest.approx(2 * math.exp(2.0))


def test_liouville_potencia_negativa_entera_y_compleja():
    # nu entero: derivada ordinaria de x^-2.
    assert liouville_potencia_negativa(1.0, 2.0, 1.0) == pytest.approx(-2.0)
    assert liouville_potencia_negativa(1.0, 2.0, 2.0) == pytest.approx(6.0)
    assert liouville_potencia_negativa(1.0, 2.0, 0.0) == pytest.approx(1.0)
    # nu=0.5: (-1)^0.5 = i, resultado imaginario puro, sin curva real.
    valor = liouville_potencia_negativa(1.0, 2.0, 0.5)
    assert abs(valor.real) < 1e-12
    assert valor.imag == pytest.approx(1.329340388, abs=1e-9)
    assert valor == pytest.approx(1.329340388j, abs=1e-9)


def test_cauchy_integral_analitica():
    assert cauchy_integral_x2_medio(2.0, 1.0) == pytest.approx(4 / 3, abs=1e-9)
    assert cauchy_integral_x2_medio(2.0, 2.0) == pytest.approx(2 / 3, abs=1e-9)
    assert cauchy_integral_x2_medio(2.0, 0.5) == pytest.approx(1.702153730, abs=1e-9)
    assert cauchy_integral_x2_medio(1.0, 1.0) == pytest.approx(1 / 6, abs=1e-9)


def test_cauchy_integral_simpson_verifica_analitica():
    assert cauchy_integral_simpson(2.0, 1.0) == pytest.approx(4 / 3, abs=1e-9)
    assert cauchy_integral_simpson(2.0, 2.0) == pytest.approx(2 / 3, abs=1e-9)
    assert cauchy_integral_simpson(1.0, 1.0) == pytest.approx(1 / 6, abs=1e-9)


def test_seno_leyenda_correcta_en_cero_y_en_pi_medio():
    # En x=0 la curva que vale 1 es alpha=1 (cos), no alpha=0.
    assert seno_rl(0.0, 0.0) == pytest.approx(0.0)
    assert seno_rl(0.0, 0.5) == pytest.approx(0.0)
    assert seno_rl(0.0, 1.0) == pytest.approx(1.0)
    # En x=pi/2 la curva que vale 1 es alpha=0 (sin), no alpha=1.
    assert seno_rl(math.pi / 2, 0.0) == pytest.approx(1.0, abs=1e-9)
    assert seno_rl(math.pi / 2, 0.5) == pytest.approx(0.619792030, abs=1e-9)
    assert seno_rl(math.pi / 2, 1.0) == pytest.approx(0.0, abs=1e-9)
    assert seno_rl(1.0, 0.5) == pytest.approx(0.846056787, abs=1e-9)


def test_fase_se_equivoca_en_cero():
    # La fase da sin(pi/4)=0.707106781 en x=0, alpha=0.5; la RL da 0.
    assert seno_fase(0.0, 0.5) == pytest.approx(0.707106781, abs=1e-9)
    assert diferencia_fase_rl_seno_cero(0.5) == pytest.approx(0.707106781, abs=1e-9)
    assert diferencia_fase_rl_seno_cero(0.0) == pytest.approx(0.0)
    # En alpha=1 ambas dan 1 en x=0, así que la diferencia es 0, no 1.
    assert diferencia_fase_rl_seno_cero(1.0) == pytest.approx(0.0, abs=1e-9)


def test_tabla_y_validacion_entradas():
    assert len(TABLA_CORREGIDA) == 5
    assert [d["autor"] for d in TABLA_CORREGIDA] == [
        "Lacroix",
        "Liouville",
        "Laurent",
        "Cauchy",
        "Caputo",
    ]
    assert all(d["error_en_lamina"] for d in TABLA_CORREGIDA)
    xs = intervalo(0, 2, 301)
    ys = np.array([seno_rl(float(x), 0.5) for x in xs])
    dx = float(xs[1] - xs[0])
    # Integral Simpson de D^0.5 sin en [0,2] = D^-0.5 sin(2) = 1.299950344.
    assert integral_simpson(ys, dx) == pytest.approx(1.299950344, abs=1e-3)
    with pytest.raises(ValueError):
        lacroix_potencia(-1.0, 2, 0.5)
    with pytest.raises(ValueError):
        lacroix_potencia(1.0, 2, 3.0)
    with pytest.raises(ValueError):
        liouville_exponencial(0.0, 1.0, 0.5)
    with pytest.raises(ValueError):
        liouville_potencia_negativa(0.0, 2.0, 0.5)
    with pytest.raises(ValueError):
        cauchy_integral_x2_medio(1.0, -0.5)
    with pytest.raises(ValueError):
        cauchy_integral_simpson(2.0, 0.5)
    with pytest.raises(ValueError):
        seno_rl(1.0, 1.5)
