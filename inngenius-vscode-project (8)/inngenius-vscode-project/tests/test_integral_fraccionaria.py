"""Tests del Caso I — Integral fraccionaria (α negativos de la lámina LiNeΔX).

Valores verificados a mano, estilo Fuenlabrada:
- f(x) = x²/2: D^-1 f = x³/6 (1/6 en x=1, 4/3 en x=2);
  D^-0.5 f = x^2.5/Γ(3.5) (0.300901111 en x=1, 1.702153730 en x=2).
- sin(x), serie RL con límite 0: D^-1 sin(1) = 1 - cos(1) = 0.459697694;
  D^-0.5 sin(1) = 0.669684260 (serie, 40 términos).
- Fase de la lámina: D^-1 sin(1) = sin(1 - π/2) = -cos(1) = -0.540302306;
  difiere de la RL en exactamente 1.
"""
import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from graficas_micromathematics import (
    derivada_fraccionaria_xp,
    integral_simpson,
    intervalo,
)
from integral_fraccionaria import (
    d_alpha_seno_fase,
    d_alpha_seno_rl,
    d_alpha_x2_medio,
    diferencia_fase_rl_seno,
)


def test_alpha_menos_uno_es_la_integral():
    assert abs(d_alpha_x2_medio(1.0, -1.0) - 1 / 6) < 1e-12
    assert abs(d_alpha_x2_medio(2.0, -1.0) - 4 / 3) < 1e-12


def test_alpha_menos_medio_valores_exactos():
    assert abs(d_alpha_x2_medio(1.0, -0.5) - 1 / math.gamma(3.5)) < 1e-12
    assert abs(d_alpha_x2_medio(2.0, -0.5) - 2**2.5 / math.gamma(3.5)) < 1e-12


def test_controles_alpha_cero_y_uno():
    assert abs(d_alpha_x2_medio(2.0, 0.0) - 2.0) < 1e-12
    assert abs(d_alpha_x2_medio(2.0, 1.0) - 2.0) < 1e-12


def test_seno_alpha_menos_uno_es_uno_menos_cos():
    assert abs(d_alpha_seno_rl(1.0, -1.0) - (1 - math.cos(1.0))) < 1e-9
    assert abs(d_alpha_seno_rl(2.0, -1.0) - (1 - math.cos(2.0))) < 1e-9


def test_seno_alpha_menos_medio_en_uno_y_dos():
    assert abs(d_alpha_seno_rl(1.0, -0.5) - 0.669684260) < 1e-8
    assert abs(d_alpha_seno_rl(2.0, -0.5) - 1.299950344) < 1e-8


def test_fase_de_la_lamina_difiere_de_rl_en_uno():
    assert abs(d_alpha_seno_fase(1.0, -1.0) - (-math.cos(1.0))) < 1e-12
    assert abs(diferencia_fase_rl_seno(1.0, -1.0) - (-1.0)) < 1e-9
    assert abs(diferencia_fase_rl_seno(1.0, -0.5)) > 0.4


def test_composicion_derivada_e_integral_devuelve_f():
    # D^-0.5 f = x^2.5/Γ(3.5); aplicar D^0.5 a esa potencia recupera f = x²/2.
    for x in (1.0, 2.0):
        compuesta = derivada_fraccionaria_xp(x, 0.5, 2.5) / math.gamma(3.5)
        assert abs(compuesta - x**2 / 2) < 1e-12


def test_simpson_de_f_es_d_menos_uno_en_dos():
    xs = intervalo(0, 2, 501)
    ys = np.array([float(x) ** 2 / 2 for x in xs])
    dx = float(xs[1] - xs[0])
    assert abs(integral_simpson(ys, dx) - d_alpha_x2_medio(2.0, -1.0)) < 1e-9


def test_rechaza_fuera_de_rango():
    for llamada in (
        lambda: d_alpha_x2_medio(1.0, -1.5),
        lambda: d_alpha_x2_medio(1.0, 2.5),
        lambda: d_alpha_x2_medio(-1.0, -0.5),
        lambda: d_alpha_seno_rl(1.0, -1.5),
        lambda: d_alpha_seno_rl(-1.0, -0.5),
    ):
        try:
            llamada()
        except ValueError:
            continue
        raise AssertionError("Se esperaba ValueError y no se lanzó")
