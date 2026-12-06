"""Tests de la plantilla estándar de gráficas (microMathematics).

Valores verificados a mano, estilo Fuenlabrada:
- ∫_0^2 x² dx = 8/3 = 2.6667 (Simpson debe darlo casi exacto, x² es de grado 2)
- cos(0) = 1, Taylor con N=0 da 1, error 0
- Ajuste lineal de y = 2x + 3 debe dar a=2, b=3, R²=1
"""
import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from graficas_micromathematics import (
    ajuste_cuadratico,
    ajuste_lineal,
    analizar,
    derivada_numerica,
    error_taylor_cos,
    intervalo,
    integral_simpson,
    mejor_ajuste,
    taylor_cos,
)


def test_intervalo_equidistante():
    xs = intervalo(0, 10, 101)
    assert len(xs) == 101
    assert xs[0] == 0.0 and xs[-1] == 10.0
    assert abs((xs[1] - xs[0]) - 0.1) < 1e-12


def test_intervalo_rechaza_rango_invalido():
    import pytest

    with pytest.raises(ValueError):
        intervalo(10, 0, 10)
    with pytest.raises(ValueError):
        intervalo(0, 10, 1)


def test_integral_x2_simpson_es_exacta():
    xs = intervalo(0, 2, 301)
    ys = xs**2
    dx = float(xs[1] - xs[0])
    assert abs(integral_simpson(ys, dx) - 8 / 3) < 1e-9


def test_analizar_x2():
    xs = intervalo(0, 2, 101)
    r = analizar(xs, xs**2)
    assert r["y_min"] == 0.0 and r["y_max"] == 4.0
    assert abs(r["media"] - 4 / 3) < 0.02
    assert abs(r["integral_simpson"] - 8 / 3) < 1e-9


def test_derivada_numerica_x2_en_2():
    # f(x)=x², f'(2)=4
    assert abs(derivada_numerica(lambda x: x**2, 2.0) - 4.0) < 1e-6


def test_taylor_cos_en_cero_y_error():
    assert taylor_cos(0.0, 0) == 1.0
    assert error_taylor_cos(0.0, 0) == 0.0
    # En x=1, con N=5 el error debe ser menor a 1e-4
    assert error_taylor_cos(1.0, 5) < 1e-4
    assert abs(taylor_cos(1.0, 5) - math.cos(1.0)) < 1e-4


def test_ajuste_lineal_perfecto():
    xs = np.array([0, 1, 2, 3, 4, 5], dtype=float)
    ys = 2 * xs + 3
    r = ajuste_lineal(xs, ys)
    assert abs(r["a"] - 2) < 1e-9
    assert abs(r["b"] - 3) < 1e-9
    assert abs(r["r2"] - 1) < 1e-9
    assert abs(r["proyectar"](10) - 23) < 1e-9


def test_mejor_ajuste_elige_cuadratico_para_x2():
    xs = np.array([0, 1, 2, 3, 4], dtype=float)
    r = mejor_ajuste(xs, xs**2)
    assert r["tipo"] == "cuadratico"
    assert r["r2"] > 0.999


def test_ajuste_cuadratico_proyecta():
    xs = np.array([0, 1, 2, 3], dtype=float)
    r = ajuste_cuadratico(xs, xs**2)
    assert abs(r["proyectar"](5) - 25) < 1e-6
