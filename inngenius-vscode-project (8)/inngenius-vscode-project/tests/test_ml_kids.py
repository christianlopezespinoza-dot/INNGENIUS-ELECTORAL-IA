"""Tests del Caso G — ML Kids: aprender ML jugando, Inngenius Kids 6-12.

Datos del mapa (docs/MAPA_ML_KIDS.md): datos [2, 4, 6, 8, 10, 12],
patrón +2, siguiente dato 14, accuracy 92%, epochs 12/20.
Valores verificados a mano:
  f(x) = 2*x + 2; f(0) = 2, f(5) = 12, f(6) = 14
  accuracy 92% -> 0.92, tasa de error 0.08
  epochs 12/20 -> progreso 0.6 = 60%, faltan 8
  integral Simpson de f en [0, 5] = 35 exacto
  (integral analítica: [x^2 + 2x]_0^5 = 25 + 10 = 35)
  derivada numérica de f = 2 en cualquier x
  ajuste lineal de los datos: y = 2*x + 2, R² = 1.0
"""
import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from ml_kids import (
    DATOS,
    accuracy_decimal,
    epochs_restantes,
    modelo,
    predecir,
    progreso_epochs,
    resumen_ml_kids,
    secuencia,
    siguiente_dato,
    tasa_error,
    termino,
)


def test_modelo_y_termino():
    assert modelo(0.0) == pytest.approx(2.0, abs=1e-9)
    assert modelo(5.0) == pytest.approx(12.0, abs=1e-9)
    assert modelo(6.0) == pytest.approx(14.0, abs=1e-9)
    assert termino(0) == pytest.approx(2.0, abs=1e-9)
    assert termino(5) == pytest.approx(12.0, abs=1e-9)
    assert termino(6) == pytest.approx(14.0, abs=1e-9)


def test_secuencia_y_siguiente():
    assert secuencia() == pytest.approx(DATOS, abs=1e-9)
    assert secuencia(3) == pytest.approx([2.0, 4.0, 6.0], abs=1e-9)
    assert siguiente_dato() == pytest.approx(14.0, abs=1e-9)
    assert predecir(12.0) == pytest.approx(26.0, abs=1e-9)


def test_accuracy_y_error():
    assert accuracy_decimal() == pytest.approx(0.92, abs=1e-9)
    assert accuracy_decimal(100.0) == pytest.approx(1.0, abs=1e-9)
    assert accuracy_decimal(0.0) == pytest.approx(0.0)
    assert tasa_error() == pytest.approx(0.08, abs=1e-9)
    assert tasa_error(100.0) == pytest.approx(0.0)


def test_epochs():
    assert progreso_epochs() == pytest.approx(0.6, abs=1e-9)
    assert progreso_epochs(20, 20) == pytest.approx(1.0, abs=1e-9)
    assert progreso_epochs(0, 20) == pytest.approx(0.0)
    assert epochs_restantes() == 8
    assert epochs_restantes(20, 20) == 0


def test_resumen():
    r = resumen_ml_kids()
    assert r["datos"] == pytest.approx(DATOS, abs=1e-9)
    assert r["paso"] == pytest.approx(2.0, abs=1e-9)
    assert r["n_datos"] == 6
    assert r["siguiente_dato"] == pytest.approx(14.0, abs=1e-9)
    assert r["accuracy_porciento"] == pytest.approx(92.0, abs=1e-9)
    assert r["accuracy_decimal"] == pytest.approx(0.92, abs=1e-9)
    assert r["tasa_error"] == pytest.approx(0.08, abs=1e-9)
    assert r["epochs_hechos"] == 12
    assert r["epochs_total"] == 20
    assert r["epochs_restantes"] == 8
    assert r["progreso_epochs"] == pytest.approx(0.6, abs=1e-9)
    assert r["n_pasos"] == 10
    assert r["pasos"][0] == "Training Data"
    assert r["pasos"][-1] == "Inngenius"


def test_simpson_de_f_da_35():
    # Control independiente con la plantilla: ∫ f dx en [0, 5] = 35.
    from graficas_micromathematics import integral_simpson, intervalo

    xs = intervalo(0, 5, 501)
    ys = np.array([modelo(float(x)) for x in xs])
    dx = float(xs[1] - xs[0])
    assert integral_simpson(ys, dx) == pytest.approx(35.0, abs=1e-6)


def test_derivada_numerica_de_f_es_2():
    # Control independiente: f'(x) = 2, por diferencia central.
    from graficas_micromathematics import derivada_numerica

    assert derivada_numerica(modelo, 2.0) == pytest.approx(2.0, abs=1e-3)
    assert derivada_numerica(modelo, 5.0) == pytest.approx(2.0, abs=1e-3)


def test_ajuste_lineal_recupera_el_patron():
    # Los datos son exactamente la recta y = 2x + 2: R² = 1.0.
    from graficas_micromathematics import ajuste_lineal

    xs = np.array([0.0, 1.0, 2.0, 3.0, 4.0, 5.0])
    ys = np.array(DATOS)
    ajuste = ajuste_lineal(xs, ys)
    assert ajuste["a"] == pytest.approx(2.0, abs=1e-9)
    assert ajuste["b"] == pytest.approx(2.0, abs=1e-9)
    assert ajuste["r2"] == pytest.approx(1.0, abs=1e-9)
    assert ajuste["proyectar"](6.0) == pytest.approx(14.0, abs=1e-9)


def test_rechaza_valores_invalidos():
    with pytest.raises(ValueError):
        termino(-1)
    with pytest.raises(ValueError):
        secuencia(0)
    with pytest.raises(ValueError):
        accuracy_decimal(101.0)
    with pytest.raises(ValueError):
        accuracy_decimal(-1.0)
    with pytest.raises(ValueError):
        progreso_epochs(21, 20)
    with pytest.raises(ValueError):
        progreso_epochs(12, 0)
    with pytest.raises(ValueError):
        epochs_restantes(12, 0)
