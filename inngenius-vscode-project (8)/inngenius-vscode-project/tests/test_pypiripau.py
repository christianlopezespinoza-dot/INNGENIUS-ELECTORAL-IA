"""Tests de la fórmula PyPyRiPaU.

Valores verificados a mano, estilo Fuenlabrada.
Triángulo de referencia: P1=(0,0,10), P2=(4,0,20), P3=(0,3,30).
  * Área = 0.5*4*3 = 6.
  * En Q=(1,1): λ1 = 1 - 1/4 - 1/3 = 5/12, λ2 = 1/4, λ3 = 1/3.
    IPS = 5/12*10 + 1/4*20 + 1/3*30 = 115/6 = 19.1667.
  * En Q=(5,0), fuera: λ = (-1/4, 5/4, 0), IPS_lineal = 22.5.
    Distancia al triángulo = 1 (al punto (4,0)), lado mayor = 5,
    d_norm = 0.2, factor_cola = 1/sqrt(1.2) = 0.91287.
    IPS = 20 + (22.5-20)*0.91287 = 22.2822.
"""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from pypiripau import (
    area_triangulo,
    coordenadas_baricentricas,
    factor_cola,
    ips_rango_3_puntos,
    ips_triangular,
    pichar_ips,
)

PUNTOS = [(0, 0, 10), (4, 0, 20), (0, 3, 30)]


def test_area_triangulo():
    assert area_triangulo((0, 0), (4, 0), (0, 3)) == 6.0


def test_baricentrica_en_vertices():
    assert coordenadas_baricentricas((0, 0), (4, 0), (0, 3), (0, 0)) == pytest.approx((1, 0, 0))
    assert coordenadas_baricentricas((0, 0), (4, 0), (0, 3), (4, 0)) == pytest.approx((0, 1, 0))
    assert coordenadas_baricentricas((0, 0), (4, 0), (0, 3), (0, 3)) == pytest.approx((0, 0, 1))


def test_baricentrica_en_centroide():
    lam = coordenadas_baricentricas((0, 0), (4, 0), (0, 3), (4 / 3, 1))
    assert lam == pytest.approx((1 / 3, 1 / 3, 1 / 3))


def test_ips_dentro_triangulo():
    r = ips_triangular(PUNTOS, (1, 1))
    assert r["dentro_del_triangulo"] is True
    assert r["ips"] == pytest.approx(115 / 6, abs=1e-9)
    assert r["ips_lineal"] == pytest.approx(115 / 6, abs=1e-9)
    assert r["factor_cola"] == 1.0
    assert r["lambdas"] == pytest.approx((5 / 12, 1 / 4, 1 / 3))


def test_ips_en_vertice_es_su_valor():
    assert ips_triangular(PUNTOS, (0, 0))["ips"] == pytest.approx(10)
    assert ips_triangular(PUNTOS, (4, 0))["ips"] == pytest.approx(20)
    assert ips_triangular(PUNTOS, (0, 3))["ips"] == pytest.approx(30)


def test_ips_fuera_sin_perder_la_cola():
    r = ips_triangular(PUNTOS, (5, 0))
    assert r["dentro_del_triangulo"] is False
    assert r["ips_lineal"] == pytest.approx(22.5)
    # No se recorta al borde (20) ni se deja en 22.5 sin freno:
    # queda entre la media (20) y el lineal (22.5), con la cola amortiguada.
    assert 20 < r["ips"] < 22.5
    assert r["ips"] == pytest.approx(22.2822, abs=1e-3)
    assert r["distancia"] == pytest.approx(1.0)
    assert r["factor_cola"] == pytest.approx(0.91287, abs=1e-4)


def test_factor_cola():
    assert factor_cola(0) == 1.0
    assert factor_cola(0.2) == pytest.approx(0.91287, abs=1e-4)
    assert factor_cola(1.0) < factor_cola(0.2) < 1.0
    with pytest.raises(ValueError):
        factor_cola(-0.1)


def test_rango_3_puntos():
    r = ips_rango_3_puntos(PUNTOS)
    assert r["ips_min"] == 10 and r["ips_max"] == 30 and r["rango"] == 20
    assert r["ips_media"] == 20.0
    assert r["area_triangulo"] == 6.0
    assert r["centroide"] == pytest.approx((4 / 3, 1.0))


def test_pichar_ips_es_alias():
    assert pichar_ips(PUNTOS, (1, 1))["ips"] == ips_triangular(PUNTOS, (1, 1))["ips"]


def test_colineales_no_hay_triangulo():
    with pytest.raises(ValueError):
        ips_triangular([(0, 0, 1), (1, 1, 2), (2, 2, 3)], (1, 0))
    with pytest.raises(ValueError):
        ips_rango_3_puntos([(0, 0, 1), (1, 0, 2)])
