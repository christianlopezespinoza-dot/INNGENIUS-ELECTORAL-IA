"""Tests de la Regresión INNGENIUS α-Fibonacci.

La fórmula es propia: ŷ(u) = a + b·u + c·u^α/Γ(1+α), u = (x-x_min)/R.
Los valores de recuperación son exactos por construcción: si los datos
nacen de esa fórmula sin ruido, el ajuste ponderado debe recuperar
a, b y c, porque el residuo cero es alcanzable con cualquier peso > 0.
"""
import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from regresion_inngenius import (
    fibonacci_pesos,
    prueba_alcance,
    prueba_extrapolacion,
    regresion_inngenius,
)


def _datos_fraccionarios(a=2.0, b=3.0, c=4.0, alpha=0.5, n=11):
    xs = np.linspace(0, 10, n)
    u = (xs - xs.min()) / (xs.max() - xs.min())
    import math

    ys = a + b * u + c * (u**alpha) / math.gamma(1 + alpha)
    return xs, ys


def test_pesos_fibonacci_truncados_en_13():
    w = fibonacci_pesos(8)
    assert list(w) == [1, 1, 2, 3, 5, 8, 13, 13]
    assert list(fibonacci_pesos(5)) == [1, 1, 2, 3, 5]


def test_recupera_coeficientes_exactos():
    xs, ys = _datos_fraccionarios()
    m = regresion_inngenius(xs, ys)
    assert abs(m["a"] - 2.0) < 1e-8
    assert abs(m["b"] - 3.0) < 1e-8
    assert abs(m["c"] - 4.0) < 1e-8
    assert abs(m["r2"] - 1.0) < 1e-12
    assert m["mae"] < 1e-9


def test_datos_lineales_r2_alto():
    xs = np.array([0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10], dtype=float)
    ys = 2 * xs + 3
    m = regresion_inngenius(xs, ys)
    # La base fraccionaria puede aproximar una recta, no es exacta, pero R² alto.
    assert m["r2"] > 0.99
    assert abs(float(m["predecir"](5.0)["y"]) - 13.0) < 0.5


def test_prueba_alcance_sin_ruido_es_estable():
    xs, ys = _datos_fraccionarios()
    r = prueba_alcance(xs, ys)
    assert r["estable"] is True
    assert r["mae_prueba"] < 1e-8
    assert r["cociente_rmse"] <= 3.0


def test_prueba_alcance_detecta_datos_que_cambian():
    # Datos que cambian de régimen en el último 30%: la prueba debe avisar.
    xs = np.linspace(0, 10, 11)
    ys = np.where(xs <= 7, xs, xs + 20 * (xs - 7))
    r = prueba_alcance(xs, ys)
    assert r["estable"] is False
    assert "NO ESTABLE" in r["veredicto"]


def test_extrapolacion_pendiente_decrece_con_c_positivo():
    xs, ys = _datos_fraccionarios(c=4.0)
    m = regresion_inngenius(xs, ys)
    ext = prueba_extrapolacion(m)
    assert [e["factor"] for e in ext] == [0.10, 0.25, 0.50]
    pendientes = [e["pendiente_du"] for e in ext]
    assert pendientes[0] > pendientes[1] > pendientes[2] > 0
    # El crecimiento se acota: de u=1 a u=1.5 no se dispara como una cuadrática.
    assert ext[-1]["y_predicho"] < m["predecir"](10.0)["y"] + 3.0 * 0.5 * 10


def test_predecir_marca_fuera_de_alcance():
    xs, ys = _datos_fraccionarios()
    m = regresion_inngenius(xs, ys)
    dentro = m["predecir"](5.0)
    fuera = m["predecir"](15.0)
    assert dentro["fuera_de_alcance"] is False
    assert fuera["fuera_de_alcance"] is True
    assert abs(fuera["distancia_alcance"] - 0.5) < 1e-9


def test_rechaza_pocos_datos_y_rango_cero():
    with pytest.raises(ValueError):
        regresion_inngenius([0, 1, 2], [1, 2, 3])
    with pytest.raises(ValueError):
        regresion_inngenius([5, 5, 5, 5, 5], [1, 2, 3, 4, 5])
    with pytest.raises(ValueError):
        regresion_inngenius([0, 1, 2, 3, 4], [1, 2, 3, 4, 5], alpha=1.5)


def test_no_es_cuadratica_en_datos_fraccionarios():
    # En datos nacidos de u^0.5, la cuadrática (x²) no recupera el modelo,
    # la INNGENIUS sí. Esto distingue la fórmula: no es polyfit(2) disfrazado.
    xs, ys = _datos_fraccionarios()
    m = regresion_inngenius(xs, ys)
    coef_q = np.polyfit(xs, ys, 2)
    y_q = np.polyval(coef_q, xs)
    r2_q = 1 - np.sum((ys - y_q) ** 2) / np.sum((ys - ys.mean()) ** 2)
    assert m["r2"] > r2_q
    assert abs(m["r2"] - 1.0) < 1e-12
