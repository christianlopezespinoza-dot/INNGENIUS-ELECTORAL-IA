"""Tests del Crypto Area Engine (CAE), docs/Area_entre_curvas.pdf.

Valores verificados a mano, estilo Fuenlabrada:
- EMA constante = constante; EMA periodo 1 = precio.
- EMA periodo 2, alpha = 2/3: [0, 10] -> [0, 6.666...].
- Área entre f=10 y g=6, ventana 3: h=4, área acumulada 4, 8, 12,
  área absoluta igual, dominancia 1.
- Dominancia 0 cuando el área absoluta es 0 (f == g).
- VWAP con typical constante = ese typical.
- Z-score de [0, 10] = [-1, 1] (media 5, desv. poblacional 5).
- Señales: 0.9 LONG fuerte, -0.9 SHORT fuerte, 0.1 SQUEEZE,
  0.4 DÉBIL, 0.7 banda intermedia.
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from crypto_area_engine import (
    anomalia_vwap,
    area_entre_curvas,
    backtest_dominancia,
    clasificar_dominancia,
    ema,
    vwap,
    z_score_serie,
)


def test_ema_constante_y_periodo_uno():
    assert np.allclose(ema([100.0] * 5, 9), 100.0)
    assert np.allclose(ema([3.0, 7.0, 11.0], 1), [3.0, 7.0, 11.0])


def test_ema_valor_a_mano():
    # alpha = 2/3: EMA[1] = (2/3)*10 + (1/3)*0 = 6.666...
    assert abs(float(ema([0.0, 10.0], 2)[1]) - 20 / 3) < 1e-12


def test_area_constante_dominancia_uno():
    r = area_entre_curvas([10.0] * 4, [6.0] * 4, ventana=3)
    assert np.allclose(r["h"], 4.0)
    assert np.allclose(r["area_acumulada"], [4.0, 8.0, 12.0, 12.0])
    assert np.allclose(r["area_absoluta"], [4.0, 8.0, 12.0, 12.0])
    assert np.allclose(r["dominancia"], 1.0)
    assert abs(r["area_total_riemann"] - 16.0) < 1e-12


def test_area_igual_dominancia_cero_sin_division_por_cero():
    r = area_entre_curvas([5.0, 5.0, 5.0], [5.0, 5.0, 5.0], ventana=3)
    assert np.allclose(r["dominancia"], 0.0)
    assert abs(r["area_total_riemann"]) < 1e-12


def test_area_cambio_de_signo():
    # h = [2, -2]: área acumulada 0, absoluta 4, dominancia 0.
    r = area_entre_curvas([2.0, 0.0], [0.0, 2.0], ventana=2)
    assert abs(float(r["area_acumulada"][1])) < 1e-12
    assert abs(float(r["area_absoluta"][1]) - 4.0) < 1e-12
    assert abs(float(r["dominancia"][1])) < 1e-12


def test_vwap_typical_constante():
    v = vwap([101.0, 101.0], [99.0, 99.0], [100.0, 100.0], [10.0, 20.0])
    assert np.allclose(v, 100.0)


def test_z_score_a_mano():
    assert np.allclose(z_score_serie([0.0, 10.0]), [-1.0, 1.0])
    assert np.allclose(z_score_serie([5.0, 5.0, 5.0]), 0.0)


def test_clasificar_dominancia_bandaspdf():
    assert clasificar_dominancia(0.9).startswith("LONG fuerte")
    assert clasificar_dominancia(-0.9).startswith("SHORT fuerte")
    assert clasificar_dominancia(0.1).startswith("SQUEEZE")
    assert clasificar_dominancia(-0.1).startswith("SQUEEZE")
    assert clasificar_dominancia(0.4).startswith("DÉBIL")
    assert clasificar_dominancia(-0.5).startswith("DÉBIL")
    assert "MODERADA" in clasificar_dominancia(0.7)


def test_backtest_es_causal_y_cuenta_todas_las_velas():
    cierres = np.linspace(100, 160, 120)
    r = backtest_dominancia(cierres)
    assert len(r["senales"]) == 120
    assert sum(r["conteo_senales"].values()) == 120
    # Tendencia alcista sostenida: la última dominancia debe ser positiva.
    assert float(r["dominancia"][-1]) > 0.8
    assert r["senales"][-1].startswith("LONG fuerte")


def test_backtest_rechaza_series_cortas():
    try:
        backtest_dominancia([100.0])
    except ValueError:
        return
    raise AssertionError("Se esperaba ValueError y no se lanzó")


def test_anomalia_vwap_sin_volumen_total():
    try:
        anomalia_vwap([1.0], [1.0], [1.0], [0.0])
    except ValueError:
        return
    raise AssertionError("Se esperaba ValueError y no se lanzó")
