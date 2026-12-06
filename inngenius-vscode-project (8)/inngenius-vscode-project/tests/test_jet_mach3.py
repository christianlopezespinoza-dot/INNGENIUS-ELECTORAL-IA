"""Tests del Caso F — Jet supersónico Mach 3, PIT SECTOR 9.

Datos de la imagen (assets/imagenes/04-botmachine-mathgarage-pit-sector-9.jpg):
Mach 3.0, fuel 78%, 3 capas, Estado OPERATIVO, Modo DESPEGUE.
Supuesto estándar, dicho de frente: velocidad del sonido
a = 343 m/s (aire a 20 °C); a 15 °C es 340.3 m/s.
Valores verificados a mano:
  v = 3 * 343 = 1029 m/s = 3704.4 km/h
  v a 15 °C = 3 * 340.3 = 1020.9 m/s = 3675.24 km/h
  s(10) = 10290 m; s(30) = 30870 m; s(60) = 61740 m = 61.74 km
  t 1 km = 0.971817 s; t 10 km = 9.718173 s; t 100 km = 97.181730 s
  1029 / 27.777778 (NEON GT) = 37.044 veces
  fuel: restante 78%, consumido 22%
"""
import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from jet_mach3 import (
    distancia,
    fuel_consumido,
    fuel_restante,
    mach_a_ms,
    ms_a_kmh,
    resumen_jet,
    tiempo_a_distancia,
    velocidad,
    velocidad_jet,
)


def test_mach_a_ms():
    assert mach_a_ms(3.0) == pytest.approx(1029.0, abs=1e-9)
    assert mach_a_ms(1.0) == pytest.approx(343.0, abs=1e-9)
    assert mach_a_ms(0.0) == pytest.approx(0.0)
    assert mach_a_ms(3.0, 340.3) == pytest.approx(1020.9, abs=1e-9)
    assert ms_a_kmh(1029.0) == pytest.approx(3704.4, abs=1e-9)
    assert ms_a_kmh(343.0) == pytest.approx(1234.8, abs=1e-9)


def test_velocidad_jet():
    assert velocidad_jet() == pytest.approx(1029.0, abs=1e-9)
    assert ms_a_kmh(velocidad_jet()) == pytest.approx(3704.4, abs=1e-9)
    assert velocidad(5.0) == pytest.approx(1029.0, abs=1e-9)
    assert velocidad(0.0) == pytest.approx(1029.0, abs=1e-9)


def test_distancia():
    v = velocidad_jet()
    assert distancia(10.0, v) == pytest.approx(10290.0, abs=1e-9)
    assert distancia(30.0, v) == pytest.approx(30870.0, abs=1e-9)
    assert distancia(60.0, v) == pytest.approx(61740.0, abs=1e-9)
    assert distancia(0.0, v) == pytest.approx(0.0)
    assert distancia(60.0, v) / 1000.0 == pytest.approx(61.74, abs=1e-9)


def test_tiempo_a_distancia():
    v = velocidad_jet()
    assert tiempo_a_distancia(1000.0, v) == pytest.approx(0.971817, abs=1e-6)
    assert tiempo_a_distancia(10000.0, v) == pytest.approx(9.718173, abs=1e-6)
    assert tiempo_a_distancia(100000.0, v) == pytest.approx(97.181730, abs=1e-6)
    assert tiempo_a_distancia(0.0, v) == pytest.approx(0.0)


def test_fuel():
    assert fuel_restante() == pytest.approx(78.0, abs=1e-9)
    assert fuel_consumido() == pytest.approx(22.0, abs=1e-9)
    assert fuel_restante(100.0) == pytest.approx(100.0)
    assert fuel_consumido(50.0) == pytest.approx(50.0)


def test_resumen():
    r = resumen_jet()
    assert r["v_ms"] == pytest.approx(1029.0, abs=1e-9)
    assert r["v_kmh"] == pytest.approx(3704.4, abs=1e-9)
    assert r["v_15c_ms"] == pytest.approx(1020.9, abs=1e-9)
    assert r["v_15c_kmh"] == pytest.approx(3675.24, abs=1e-9)
    assert r["s_60s_m"] == pytest.approx(61740.0, abs=1e-9)
    assert r["s_60s_km"] == pytest.approx(61.74, abs=1e-9)
    assert r["t_100km_s"] == pytest.approx(97.181730, abs=1e-6)
    assert r["veces_neon_gt"] == pytest.approx(37.044, abs=1e-3)
    assert r["capas"] == 3


def test_simpson_de_v_da_la_distancia():
    # Control independiente con la plantilla: ∫ v dt en [0, 60] = 61740 m.
    from graficas_micromathematics import integral_simpson, intervalo

    v = velocidad_jet()
    xs = intervalo(0, 60, 601)
    vs = np.array([velocidad(float(t), v) for t in xs])
    dx = float(xs[1] - xs[0])
    assert integral_simpson(vs, dx) == pytest.approx(61740.0, abs=1e-6)


def test_derivada_numerica_de_s_es_v():
    # Control independiente: s'(t) = v, por diferencia central.
    from graficas_micromathematics import derivada_numerica

    v = velocidad_jet()
    assert derivada_numerica(lambda t: distancia(t, v), 30.0) == pytest.approx(v, abs=1e-3)
    assert derivada_numerica(lambda t: distancia(t, v), 10.0) == pytest.approx(v, abs=1e-3)


def test_rechaza_valores_invalidos():
    with pytest.raises(ValueError):
        mach_a_ms(-3.0)
    with pytest.raises(ValueError):
        mach_a_ms(3.0, 0.0)
    with pytest.raises(ValueError):
        velocidad(-1.0)
    with pytest.raises(ValueError):
        distancia(-1.0)
    with pytest.raises(ValueError):
        tiempo_a_distancia(-1000.0)
    with pytest.raises(ValueError):
        fuel_restante(101.0)
