"""Tests del Caso K — F1 Fractional Bot V12.

Valores verificados a mano, estilo Fuenlabrada:
- Recta +1 por vela: v_frac = sqrt(11)/Gamma(1.5) = 3.742410.
- y = u^2/2: v_frac = 11^1.5/Gamma(2.5) = 27.444342, exacto.
- Serie constante: v_frac = 0.
- Bot sintético (las 120 velas del CAE): score en vela 119 =
  -0.708374 (SHORT fuerte), en vela 90 = -0.134755 (NEUTRAL),
  en vela 30 = 0.834134 (LONG fuerte).
"""
import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from f1_fractional_bot import (
    bot_v12,
    clasificar_score,
    derivada_fraccionaria_ajuste,
    velocidad_fraccionaria,
)


def _velas_sinteticas(n: int = 120):
    t = np.arange(n, dtype=float)
    subida = 100 + 0.8 * t + 3 * np.sin(t / 6)
    bajada = 148 - 0.8 * (t - 60) + 3 * np.sin(t / 6)
    return np.where(t < 60, subida, bajada)


def test_recta_mas_uno_da_3_742410():
    r = velocidad_fraccionaria(100 + np.arange(12, dtype=float))
    assert abs(r["a"]) < 1e-12
    assert abs(r["b"] - 1.0) < 1e-12
    assert abs(r["v_frac"] - 3.742410) < 1e-6
    assert abs(r["v_frac"] - math.sqrt(11) / math.gamma(1.5)) < 1e-12


def test_constante_da_cero():
    r = velocidad_fraccionaria(np.full(12, 100.0))
    assert abs(r["a"]) < 1e-12
    assert abs(r["b"]) < 1e-12
    assert abs(r["v_frac"]) < 1e-12
    assert abs(r["s_frac"]) < 1e-12


def test_cuadratica_u2_medio_da_27_444342():
    r = velocidad_fraccionaria(np.array([x ** 2 / 2 for x in range(12)], dtype=float))
    assert abs(r["a"] - 0.5) < 1e-12
    assert abs(r["b"]) < 1e-12
    assert abs(r["v_frac"] - 27.444342) < 1e-6
    assert abs(r["v_frac"] - 11 ** 1.5 / math.gamma(2.5)) < 1e-9


def test_derivada_fraccionaria_ajuste_controles():
    # a=0, b=1, u=11: sqrt(11)/Gamma(1.5); a=1, b=0, u=2: 2*2^1.5/Gamma(2.5).
    assert abs(derivada_fraccionaria_ajuste(0.0, 1.0, 11.0) - 3.742410) < 1e-6
    assert abs(derivada_fraccionaria_ajuste(1.0, 0.0, 2.0) - 2 * 2 ** 1.5 / math.gamma(2.5)) < 1e-12
    assert derivada_fraccionaria_ajuste(1.0, 1.0, 0.0) == 0.0


def test_clasificar_score_umbrales():
    assert clasificar_score(0.61) == "LONG fuerte — HOLD"
    assert clasificar_score(-0.61) == "SHORT fuerte — HOLD"
    assert clasificar_score(0.0) == "NEUTRAL — SQUEEZE, espera"
    assert clasificar_score(0.19) == "NEUTRAL — SQUEEZE, espera"
    assert clasificar_score(0.4) == "TENDENCIA MODERADA LONG"
    assert clasificar_score(-0.4) == "TENDENCIA MODERADA SHORT"
    assert clasificar_score(0.6) == "TENDENCIA MODERADA LONG"
    assert clasificar_score(-0.6) == "TENDENCIA MODERADA SHORT"


def test_bot_sintetico_valores_clave():
    r = bot_v12(_velas_sinteticas())
    assert abs(float(r["score"][119]) - (-0.708374)) < 1e-6
    assert r["senales"][119] == "SHORT fuerte — HOLD"
    assert abs(float(r["score"][90]) - (-0.134755)) < 1e-6
    assert r["senales"][90] == "NEUTRAL — SQUEEZE, espera"
    assert abs(float(r["score"][30]) - 0.834134) < 1e-6
    assert r["senales"][30] == "LONG fuerte — HOLD"
    assert abs(float(r["v_frac"][90]) - (-3.433904)) < 1e-6


def test_bot_conteo_suma_109_y_primeras_sin_datos():
    r = bot_v12(_velas_sinteticas())
    assert r["n_evaluadas"] == 109
    assert sum(r["conteo_senales"].values()) == 109
    assert r["conteo_senales"]["LONG fuerte — HOLD"] == 51
    assert r["conteo_senales"]["SHORT fuerte — HOLD"] == 17
    assert r["conteo_senales"]["NEUTRAL — SQUEEZE, espera"] == 19
    assert r["conteo_senales"]["TENDENCIA MODERADA LONG"] == 11
    assert r["conteo_senales"]["TENDENCIA MODERADA SHORT"] == 11
    assert all(np.isnan(r["score"][:11]))
    assert all(s == "SIN DATOS — faltan 12 velas" for s in r["senales"][:11])
    assert all(-1.0 <= float(s) <= 1.0 for s in r["score"][11:])


def test_bot_rechaza_series_cortas_e_invalidas():
    for llamada in (
        lambda: bot_v12([100.0] * 11),
        lambda: bot_v12([]),
        lambda: velocidad_fraccionaria([100.0] * 11),
        lambda: velocidad_fraccionaria([100.0] * 13),
        lambda: derivada_fraccionaria_ajuste(1.0, 1.0, -1.0),
        lambda: derivada_fraccionaria_ajuste(1.0, 1.0, 1.0, alpha=1.5),
    ):
        try:
            llamada()
        except ValueError:
            continue
        raise AssertionError("Se esperaba ValueError y no se lanzó")


def test_bot_es_causal_solo_mira_atras():
    # Cambiar solo la última vela no cambia la señal de la vela anterior.
    cierres = _velas_sinteticas()
    r1 = bot_v12(cierres)
    cierres2 = cierres.copy()
    cierres2[-1] = cierres2[-1] + 50.0
    r2 = bot_v12(cierres2)
    assert float(r1["score"][118]) == float(r2["score"][118])
    assert r1["senales"][118] == r2["senales"][118]
    assert float(r1["score"][119]) != float(r2["score"][119])
