"""Tests de diferenciales de orden superior.

Ejemplo verificado a mano, estilo Fuenlabrada, y = 4x^5 - 5x^2 - 1:
  y'   = 20x^4 - 10x,   y''  = 80x^3 - 10,   y''' = 240x^2.
  En x=1: y=-2, y'=10, y''=70, y'''=240.
  En x=2: y=107, y'=300, y''=630, y'''=960.
  Con dx=1: dy=10, d2y=70, d3y=240 en x=1.
"""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from diferenciales import (
    EJEMPLO_COEFS,
    derivada_en,
    derivar_polinomio,
    diferencial,
    diferenciales_ejemplo,
    evaluar_polinomio,
    polinomio_a_texto,
)


def test_derivadas_del_ejemplo():
    assert derivar_polinomio(EJEMPLO_COEFS, 1) == [0, -10, 0, 0, 20]
    assert derivar_polinomio(EJEMPLO_COEFS, 2) == [-10, 0, 0, 80]
    assert derivar_polinomio(EJEMPLO_COEFS, 3) == [0, 0, 240]
    assert derivar_polinomio(EJEMPLO_COEFS, 4) == [0, 480]
    assert derivar_polinomio(EJEMPLO_COEFS, 5) == [480]


def test_derivar_mas_alla_del_grado_da_cero():
    assert derivar_polinomio(EJEMPLO_COEFS, 6) == [0]
    assert derivar_polinomio(EJEMPLO_COEFS, 10) == [0]
    assert derivar_polinomio(EJEMPLO_COEFS, 0) == EJEMPLO_COEFS


def test_valores_en_x_igual_1():
    assert evaluar_polinomio(EJEMPLO_COEFS, 1) == pytest.approx(-2)
    assert derivada_en(EJEMPLO_COEFS, 1, 1) == pytest.approx(10)
    assert derivada_en(EJEMPLO_COEFS, 1, 2) == pytest.approx(70)
    assert derivada_en(EJEMPLO_COEFS, 1, 3) == pytest.approx(240)


def test_valores_en_x_igual_2():
    assert evaluar_polinomio(EJEMPLO_COEFS, 2) == pytest.approx(107)
    assert derivada_en(EJEMPLO_COEFS, 2, 1) == pytest.approx(300)
    assert derivada_en(EJEMPLO_COEFS, 2, 2) == pytest.approx(630)
    assert derivada_en(EJEMPLO_COEFS, 2, 3) == pytest.approx(960)


def test_diferenciales_con_dx_1_en_x_1():
    r = diferenciales_ejemplo(1, dx=1.0)
    assert r["y"] == pytest.approx(-2)
    assert r["dy"] == pytest.approx(10)
    assert r["d2y"] == pytest.approx(70)
    assert r["d3y"] == pytest.approx(240)


def test_diferenciales_escalan_con_dx_a_la_n():
    # d3y = 240x^2 * dx^3: con dx=0.1 en x=1, 240 * 0.001 = 0.24.
    assert diferencial(EJEMPLO_COEFS, 1, 0.1, 3) == pytest.approx(0.24)
    assert diferencial(EJEMPLO_COEFS, 1, 0.1, 1) == pytest.approx(1.0)
    assert diferencial(EJEMPLO_COEFS, 1, 0.1, 2) == pytest.approx(0.70)
    # Orden 0 es la función misma, sin dx.
    assert diferencial(EJEMPLO_COEFS, 1, 0.1, 0) == pytest.approx(-2)


def test_diferenciales_en_x_2_con_dx_1():
    r = diferenciales_ejemplo(2, dx=1.0)
    assert r["dy"] == pytest.approx(300)
    assert r["d2y"] == pytest.approx(630)
    assert r["d3y"] == pytest.approx(960)


def test_polinomio_a_texto():
    assert polinomio_a_texto(EJEMPLO_COEFS) == "4x^5 - 5x^2 - 1"
    assert polinomio_a_texto([0, -10, 0, 0, 20]) == "20x^4 - 10x"
    assert polinomio_a_texto([0]) == "0"


def test_rechaza_orden_negativo_y_vacio():
    with pytest.raises(ValueError):
        derivar_polinomio(EJEMPLO_COEFS, -1)
    with pytest.raises(ValueError):
        diferencial(EJEMPLO_COEFS, 1, 1.0, -1)
    with pytest.raises(ValueError):
        evaluar_polinomio([], 1)


def test_derivada_numerica_coincide_con_la_exacta():
    # Control independiente: diferencia central de f' en x=1 debe dar ~70 (f'').
    from graficas_micromathematics import derivada_numerica

    f_prima = lambda x: derivada_en(EJEMPLO_COEFS, x, 1)
    assert derivada_numerica(f_prima, 1.0) == pytest.approx(70, abs=1e-4)
