"""Tests del Caso H — De Chango a Inngenius: dueño de negocio con IA.

Datos del mapa (docs/MAPA_CHANGO_A_INNGENIUS.md): 10 niveles,
10 puntos por nivel, 100 puntos en total, flujo de 4 pasos
IDEA -> INVESTIGAR -> ESQUEMA -> PUBLICAR, 1 tarea diaria.
Valores verificados a mano:
  p(x) = 10*x; p(0) = 0, p(5) = 50, p(10) = 100
  progreso nivel 5 = 0.5 = 50%; en nivel 7 faltan 30 puntos
  70 puntos -> nivel 7
  flujo: tras ESQUEMA (paso 2) van 3/4 = 0.75
  1 tarea/día: 7 días -> 7, 30 días -> 30
  integral Simpson de p en [0, 10] = 500 exacto
  (integral analítica: [5x^2]_0^10 = 500)
  derivada numérica de p = 10 en cualquier x
  ajuste lineal de los puntos: y = 10*x + 0, R² = 1.0
"""
import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from chango_inngenius import (
    NIVELES,
    avance_flujo,
    modelo,
    nivel_desde_puntos,
    progreso,
    puntos,
    puntos_restantes,
    resumen_chango,
    tareas_automatizadas,
)


def test_modelo_y_puntos():
    assert modelo(0.0) == pytest.approx(0.0, abs=1e-9)
    assert modelo(5.0) == pytest.approx(50.0, abs=1e-9)
    assert modelo(10.0) == pytest.approx(100.0, abs=1e-9)
    assert puntos(0) == pytest.approx(0.0, abs=1e-9)
    assert puntos(5) == pytest.approx(50.0, abs=1e-9)
    assert puntos(10) == pytest.approx(100.0, abs=1e-9)


def test_progreso_y_restantes():
    assert progreso(0) == pytest.approx(0.0, abs=1e-9)
    assert progreso(5) == pytest.approx(0.5, abs=1e-9)
    assert progreso(10) == pytest.approx(1.0, abs=1e-9)
    assert puntos_restantes(7) == pytest.approx(30.0, abs=1e-9)
    assert puntos_restantes(10) == pytest.approx(0.0, abs=1e-9)


def test_nivel_desde_puntos():
    assert nivel_desde_puntos(0.0) == pytest.approx(0.0, abs=1e-9)
    assert nivel_desde_puntos(70.0) == pytest.approx(7.0, abs=1e-9)
    assert nivel_desde_puntos(100.0) == pytest.approx(10.0, abs=1e-9)


def test_flujo_y_tareas():
    assert avance_flujo(0) == pytest.approx(0.25, abs=1e-9)
    assert avance_flujo(2) == pytest.approx(0.75, abs=1e-9)
    assert avance_flujo(3) == pytest.approx(1.0, abs=1e-9)
    assert tareas_automatizadas(0) == 0
    assert tareas_automatizadas(7) == 7
    assert tareas_automatizadas(30) == 30


def test_resumen():
    r = resumen_chango()
    assert r["n_niveles"] == 10
    assert r["niveles"][0] == "Fundamentos Chango"
    assert r["niveles"][-1] == "Conviértete en Inngenius"
    assert r["puntos_por_nivel"] == 10
    assert r["total_puntos"] == 100
    assert r["puntos_nivel_5"] == pytest.approx(50.0, abs=1e-9)
    assert r["puntos_nivel_10"] == pytest.approx(100.0, abs=1e-9)
    assert r["progreso_nivel_5"] == pytest.approx(0.5, abs=1e-9)
    assert r["puntos_restantes_nivel_7"] == pytest.approx(30.0, abs=1e-9)
    assert r["flujo"] == ["IDEA", "INVESTIGAR", "ESQUEMA", "PUBLICAR"]
    assert r["n_pasos_flujo"] == 4
    assert r["avance_flujo_esquema"] == pytest.approx(0.75, abs=1e-9)
    assert r["tareas_7_dias"] == 7
    assert r["tareas_30_dias"] == 30


def test_simpson_de_p_da_500():
    # Control independiente con la plantilla: ∫ p dx en [0, 10] = 500.
    from graficas_micromathematics import integral_simpson, intervalo

    xs = intervalo(0, 10, 501)
    ys = np.array([modelo(float(x)) for x in xs])
    dx = float(xs[1] - xs[0])
    assert integral_simpson(ys, dx) == pytest.approx(500.0, abs=1e-6)


def test_derivada_numerica_de_p_es_10():
    # Control independiente: p'(x) = 10, por diferencia central.
    from graficas_micromathematics import derivada_numerica

    assert derivada_numerica(modelo, 5.0) == pytest.approx(10.0, abs=1e-3)
    assert derivada_numerica(modelo, 10.0) == pytest.approx(10.0, abs=1e-3)


def test_ajuste_lineal_recupera_el_patron():
    # Los puntos son exactamente la recta y = 10x: R² = 1.0.
    from graficas_micromathematics import ajuste_lineal

    xs = np.array([float(n) for n in range(11)])
    ys = np.array([puntos(n) for n in range(11)])
    ajuste = ajuste_lineal(xs, ys)
    assert ajuste["a"] == pytest.approx(10.0, abs=1e-9)
    assert ajuste["b"] == pytest.approx(0.0, abs=1e-9)
    assert ajuste["r2"] == pytest.approx(1.0, abs=1e-9)
    assert ajuste["proyectar"](10.0) == pytest.approx(100.0, abs=1e-9)


def test_rechaza_valores_invalidos():
    with pytest.raises(ValueError):
        puntos(-1)
    with pytest.raises(ValueError):
        puntos(11)
    with pytest.raises(ValueError):
        puntos(5.0)
    with pytest.raises(ValueError):
        nivel_desde_puntos(101.0)
    with pytest.raises(ValueError):
        nivel_desde_puntos(-1.0)
    with pytest.raises(ValueError):
        avance_flujo(4)
    with pytest.raises(ValueError):
        avance_flujo(-1)
    with pytest.raises(ValueError):
        tareas_automatizadas(-1)
