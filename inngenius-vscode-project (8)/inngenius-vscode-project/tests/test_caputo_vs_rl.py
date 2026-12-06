"""Tests del Caso J — Caputo vs Riemann-Liouville.

Valores verificados a mano con las fórmulas de Γ:
  D^0.5_C (1 + x²/2) = x^1.5/Γ(2.5); D^0.5_RL = Caputo + x^-0.5/Γ(0.5).
  1/Γ(2.5) = 0.752252778, 1/Γ(0.5) = 1/√π = 0.564189584.
"""
import math
import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from caputo_vs_rl import (
    caputo_seno_mas_uno,
    caputo_uno_mas_x2_medio,
    caputo_x2_medio,
    diferencia_rl_caputo,
    rl_constante,
    rl_seno_mas_uno,
    rl_uno_mas_x2_medio,
)
from graficas_micromathematics import integral_simpson, intervalo


def test_caputo_constante_desaparece():
    # Caputo de 1 + x²/2 es igual a Caputo de x²/2: la constante no aporta.
    assert caputo_uno_mas_x2_medio(1.0, 0.5) == pytest.approx(0.752252778, abs=1e-9)
    assert caputo_uno_mas_x2_medio(1.0, 0.5) == pytest.approx(caputo_x2_medio(1.0, 0.5))
    assert caputo_uno_mas_x2_medio(2.0, 0.5) == pytest.approx(2.127692162, abs=1e-9)


def test_rl_constante_uno_sobre_raiz_pi():
    assert rl_constante(1.0, 0.5) == pytest.approx(1 / math.sqrt(math.pi), abs=1e-9)
    assert rl_constante(1.0, 0.5) == pytest.approx(0.564189584, abs=1e-9)
    assert rl_constante(2.0, 0.5) == pytest.approx(0.398942280, abs=1e-9)


def test_rl_uno_mas_x2_medio_en_uno():
    # RL = Caputo + 1/√π = 0.752252778 + 0.564189584 = 1.316442362.
    assert rl_uno_mas_x2_medio(1.0, 0.5) == pytest.approx(1.316442362, abs=1e-9)


def test_diferencia_en_dos():
    assert diferencia_rl_caputo(2.0, 0.5) == pytest.approx(0.398942280, abs=1e-9)
    assert rl_uno_mas_x2_medio(2.0, 0.5) == pytest.approx(2.526634443, abs=1e-9)
    assert rl_uno_mas_x2_medio(2.0, 0.5) - caputo_uno_mas_x2_medio(2.0, 0.5) == pytest.approx(
        diferencia_rl_caputo(2.0, 0.5)
    )


def test_controles_alpha_cero_y_uno():
    # α = 0: ambas dan f(2) = 3. α = 1: ambas dan f'(2) = 2.
    assert rl_uno_mas_x2_medio(2.0, 0.0) == pytest.approx(3.0)
    assert caputo_uno_mas_x2_medio(2.0, 0.0) == pytest.approx(3.0)
    assert rl_uno_mas_x2_medio(2.0, 1.0) == pytest.approx(2.0)
    assert caputo_uno_mas_x2_medio(2.0, 1.0) == pytest.approx(2.0)
    assert caputo_x2_medio(2.0, 2.0) == pytest.approx(1.0)  # f'' = 1
    # En α = 0, Caputo también devuelve la función completa, constante incluida.
    assert caputo_seno_mas_uno(1.0, 0.0) == pytest.approx(1.0 + math.sin(1.0))
    assert rl_seno_mas_uno(1.0, 0.0) == pytest.approx(1.0 + math.sin(1.0))


def test_seno_mas_uno_misma_diferencia():
    # La diferencia solo depende de f(0) = 1, no del resto de la función.
    assert caputo_seno_mas_uno(1.0, 0.5) == pytest.approx(0.846056787, abs=1e-6)
    assert rl_seno_mas_uno(1.0, 0.5) == pytest.approx(1.410246370, abs=1e-6)
    assert rl_seno_mas_uno(1.0, 0.5) - caputo_seno_mas_uno(1.0, 0.5) == pytest.approx(
        1 / math.sqrt(math.pi), abs=1e-6
    )


def test_diferencia_escala_con_f0():
    assert diferencia_rl_caputo(1.0, 0.5, f0=2.0) == pytest.approx(
        2 / math.sqrt(math.pi), abs=1e-9
    )
    assert diferencia_rl_caputo(1.0, 0.5, f0=0.0) == pytest.approx(0.0)


def test_integral_simpson_caputo():
    # ∫₀² D^0.5_C f dx = 2^2.5/(2.5·Γ(2.5)) = 1.702153730, igual que el Caso D.
    xs = intervalo(0, 2, 301)
    ys = np.array([caputo_uno_mas_x2_medio(float(x), 0.5) for x in xs])
    dx = float(xs[1] - xs[0])
    assert integral_simpson(ys, dx) == pytest.approx(1.702153730, abs=1e-3)


def test_validacion_entradas():
    with pytest.raises(ValueError):
        rl_uno_mas_x2_medio(1.0, 1.5)  # RL de 1 + x²/2 solo se programa en [0, 1]
    with pytest.raises(ValueError):
        rl_constante(0.0, 0.5)  # diverge en x = 0
    with pytest.raises(ValueError):
        rl_constante(1.0, -0.5)
    with pytest.raises(ValueError):
        caputo_x2_medio(-1.0, 0.5)
