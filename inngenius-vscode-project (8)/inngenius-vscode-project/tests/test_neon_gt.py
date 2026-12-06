"""Tests del Caso E — NEON GT CONCEPT.

Datos de la imagen (assets/imagenes/03-neon-gt-concept.jpg):
100 km/h en 1.8 s, ~1200 HP, 4620 x 2100 x 1080 mm.
Valores verificados a mano:
  100 km/h = 27.777778 m/s
  a = 27.777778 / 1.8 = 15.432099 m/s^2 = 1.5731 g (g = 9.81)
  s(1.8) = (1/2)*a*1.8^2 = 25.0 m exactos
  s(1.0) = 7.716049 m; v(1.0) = 15.432099 m/s = 55.555556 km/h
  t a 60 km/h = 1.08 s; t a 50 km/h = 0.90 s
  1200 HP métricos = 882.5985 kW; imperiales = 894.839846 kW
  huella = 4.62 * 2.10 = 9.702 m^2
"""
import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from neon_gt import (
    aceleracion_media,
    aceleracion_neon,
    distancia,
    hp_a_kw,
    huella_m2,
    kmh_a_ms,
    ms_a_kmh,
    resumen_neon,
    tiempo_a_velocidad,
    velocidad,
)


def test_conversion_kmh_ms():
    assert kmh_a_ms(100.0) == pytest.approx(27.777778, abs=1e-6)
    assert kmh_a_ms(0.0) == pytest.approx(0.0)
    assert ms_a_kmh(27.777778) == pytest.approx(100.0, abs=1e-4)
    assert ms_a_kmh(kmh_a_ms(60.0)) == pytest.approx(60.0)


def test_aceleracion_neon():
    assert aceleracion_neon() == pytest.approx(15.432099, abs=1e-6)
    assert aceleracion_neon() / 9.81 == pytest.approx(1.5731, abs=1e-4)
    assert aceleracion_media(27.777778, 1.8) == pytest.approx(15.432099, abs=1e-6)


def test_velocidad_y_distancia():
    a = aceleracion_neon()
    assert velocidad(1.8, a) == pytest.approx(27.777778, abs=1e-6)
    assert velocidad(1.0, a) == pytest.approx(15.432099, abs=1e-6)
    assert ms_a_kmh(velocidad(1.0, a)) == pytest.approx(55.555556, abs=1e-4)
    assert velocidad(0.0, a) == pytest.approx(0.0)
    assert distancia(1.8, a) == pytest.approx(25.0, abs=1e-9)
    assert distancia(1.0, a) == pytest.approx(7.716049, abs=1e-6)
    assert distancia(0.9, a) == pytest.approx(6.25, abs=1e-9)


def test_tiempo_a_velocidad():
    a = aceleracion_neon()
    assert tiempo_a_velocidad(60.0, a) == pytest.approx(1.08, abs=1e-9)
    assert tiempo_a_velocidad(50.0, a) == pytest.approx(0.90, abs=1e-9)
    assert tiempo_a_velocidad(100.0, a) == pytest.approx(1.8, abs=1e-9)
    assert tiempo_a_velocidad(0.0, a) == pytest.approx(0.0)


def test_potencia_hp_a_kw():
    assert hp_a_kw(1200.0) == pytest.approx(882.5985, abs=1e-4)
    assert hp_a_kw(1200.0, 745.699872) == pytest.approx(894.839846, abs=1e-4)
    assert hp_a_kw(0.0) == pytest.approx(0.0)


def test_huella_y_resumen():
    assert huella_m2() == pytest.approx(9.702, abs=1e-9)
    r = resumen_neon()
    assert r["a_ms2"] == pytest.approx(15.432099, abs=1e-6)
    assert r["distancia_0_100_m"] == pytest.approx(25.0, abs=1e-9)
    assert r["t_60_kmh_s"] == pytest.approx(1.08, abs=1e-9)
    assert r["potencia_kw_metrica"] == pytest.approx(882.5985, abs=1e-4)
    assert r["largo_ancho"] == pytest.approx(2.2, abs=1e-9)


def test_simpson_de_v_da_la_distancia():
    # Control independiente con la plantilla: ∫ v dt en [0, 1.8] = 25.0 m.
    from graficas_micromathematics import integral_simpson, intervalo

    a = aceleracion_neon()
    xs = intervalo(0, 1.8, 181)
    vs = np.array([velocidad(float(t), a) for t in xs])
    dx = float(xs[1] - xs[0])
    assert integral_simpson(vs, dx) == pytest.approx(25.0, abs=1e-9)


def test_derivada_numerica_de_v_es_a():
    # Control independiente: v'(t) = a, por diferencia central.
    from graficas_micromathematics import derivada_numerica

    a = aceleracion_neon()
    assert derivada_numerica(lambda t: velocidad(t, a), 1.0) == pytest.approx(a, abs=1e-4)
    assert derivada_numerica(lambda t: velocidad(t, a), 0.5) == pytest.approx(a, abs=1e-4)


def test_rechaza_valores_invalidos():
    with pytest.raises(ValueError):
        aceleracion_media(10.0, 0.0)
    with pytest.raises(ValueError):
        velocidad(-1.0)
    with pytest.raises(ValueError):
        distancia(-1.0)
    with pytest.raises(ValueError):
        tiempo_a_velocidad(-10.0)
    with pytest.raises(ValueError):
        hp_a_kw(-1200.0)
