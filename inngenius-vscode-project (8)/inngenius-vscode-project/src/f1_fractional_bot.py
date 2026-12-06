"""Caso K — F1 Fractional Bot V12.

Fuente: ``assets/imagenes/05-f1-fractional-bot-v12.jpg``.
Monoplaza de F1 en blanco dentro de un círculo dorado, espiral de
Fibonacci arriba a la derecha y velas japonesas abajo. El bot une
los tres hilos de la imagen con piezas ya programadas en INNGENIUS:

- Derivada fraccionaria, Caso D: D^0.5 de una potencia, con
  D^alpha x^p = Gamma(p+1) / Gamma(p+1-alpha) * x^(p-alpha).
- Área entre curvas, Crypto Area Engine: EMA9 (f) vs EMA21 (g),
  ventana 50, dominancia en [-1, 1] y sus señales del PDF.
- Ventana V12: 12 velas, como el nombre del bot. Es el número de
  velas que el bot mira hacia atrás, no una versión de software
  que venga de fuera.

Modelo propio (construcción de INNGENIUS, no del PDF ni de la imagen):
en cada vela i >= 11 se ajusta, por mínimos cuadrados, una
cuadrática sin término constante a los últimos 12 cierres,
relativos al primer cierre de la ventana:

    y(u) = a*u^2 + b*u,   u = 0..11,   y = cierre - cierre[i-11]

Sin término constante porque y(0) = 0 por construcción. Su
derivada fraccionaria de orden alpha = 0.5 en u = 11 es la
"velocidad fraccionaria" del bot:

    v_frac = a * Gamma(3)/Gamma(2.5) * 11^1.5
           + b * Gamma(2)/Gamma(1.5) * 11^0.5

Se normaliza con tanh(v_frac / 3.0) a [-1, 1] y se combina
con la dominancia del CAE, mitad y mitad:

    S = 0.5 * dominancia + 0.5 * tanh(v_frac / 3.0)

Señales (umbrales propios, en la misma escala que el CAE):
    S >  0.6  -> LONG fuerte — HOLD
    S < -0.6  -> SHORT fuerte — HOLD
    |S| < 0.2 -> NEUTRAL — SQUEEZE, espera
    0.2 <= S <= 0.6  -> TENDENCIA MODERADA LONG
    -0.6 <= S <= -0.2 -> TENDENCIA MODERADA SHORT

Controles, estilo Fuenlabrada:
- Serie constante: a = b = 0, v_frac = 0, s_frac = 0.
- Recta +1 por vela: v_frac = sqrt(11) / Gamma(1.5) = 3.742410.
- y = u^2/2: v_frac = 11^1.5 / Gamma(2.5) = 27.444342, exacto
  por la fórmula analítica del Caso D.

Límites honestos:
- "F1" en el nombre es la identidad del logo, no un dato de F1
  que entre en la fórmula. Los datos de F1 de Christian (pole
  de Hadjar, frenadas en Yas Marina) están en workspace/f1,
  no en este caso.
- Los pesos 0.5 / 0.5, la escala 3.0 y los umbrales 0.6 / 0.2
  son una construcción propia, no vienen de la imagen ni del PDF.
- El ejemplo usa las mismas 120 velas SINTÉTICAS del CAE
  (subida y luego bajada). Es backtesting, no una señal para
  operar con dinero real.
- La señal de una vela usa solo velas hasta esa vela: es causal.
  Las primeras 11 velas no tienen señal porque no hay 12 velas.
"""
from __future__ import annotations

import math

import numpy as np

from crypto_area_engine import backtest_dominancia

ALPHA = 0.5
VENTANA = 12
ESCALA_FRACCIONARIA = 3.0
PESO_AREA = 0.5
PESO_FRACCIONARIO = 0.5
UMBRAL_FUERTE = 0.6
UMBRAL_NEUTRAL = 0.2


def derivada_fraccionaria_ajuste(a: float, b: float, u: float, alpha: float = ALPHA) -> float:
    """D^alpha de y(u) = a*u^2 + b*u, para u >= 0 y 0 <= alpha <= 1.

    D^alpha u^2 = Gamma(3)/Gamma(3-alpha) * u^(2-alpha)
    D^alpha u   = Gamma(2)/Gamma(2-alpha) * u^(1-alpha)
    """
    if u < 0:
        raise ValueError("u debe ser >= 0")
    if not 0 <= alpha <= 1:
        raise ValueError("alpha debe estar en [0, 1] para este ajuste")
    if u == 0:
        return 0.0
    return float(
        a * math.gamma(3) / math.gamma(3 - alpha) * u ** (2 - alpha)
        + b * math.gamma(2) / math.gamma(2 - alpha) * u ** (1 - alpha)
    )


def velocidad_fraccionaria(ventana_cierres, alpha: float = ALPHA) -> dict:
    """Velocidad fraccionaria de 12 cierres: ajuste + D^0.5 en u = 11.

    Devuelve a, b, v_frac y s_frac = tanh(v_frac / 3.0).
    La ventana debe tener exactamente 12 cierres finitos.
    """
    p = np.asarray(ventana_cierres, dtype=float)
    if len(p) != VENTANA:
        raise ValueError(f"La ventana del bot V12 necesita {VENTANA} cierres, trae {len(p)}")
    if np.isnan(p).any() or not np.isfinite(p).all():
        raise ValueError("La ventana no acepta NaN ni infinitos")
    u = np.arange(VENTANA, dtype=float)
    y = p - p[0]
    matriz = np.column_stack([u ** 2, u])
    coef, _, _, _ = np.linalg.lstsq(matriz, y, rcond=None)
    a, b = float(coef[0]), float(coef[1])
    v_frac = derivada_fraccionaria_ajuste(a, b, float(VENTANA - 1), alpha)
    return {
        "a": a,
        "b": b,
        "v_frac": float(v_frac),
        "s_frac": float(math.tanh(v_frac / ESCALA_FRACCIONARIA)),
        "alpha": float(alpha),
        "ventana": int(VENTANA),
    }


def clasificar_score(score: float) -> str:
    """Señal del bot para un score S en [-1, 1]."""
    s = float(score)
    if s > UMBRAL_FUERTE:
        return "LONG fuerte — HOLD"
    if s < -UMBRAL_FUERTE:
        return "SHORT fuerte — HOLD"
    if abs(s) < UMBRAL_NEUTRAL:
        return "NEUTRAL — SQUEEZE, espera"
    if s > 0:
        return "TENDENCIA MODERADA LONG"
    return "TENDENCIA MODERADA SHORT"


def bot_v12(cierres) -> dict:
    """Bot V12 completo sobre una serie de cierres: CAE + fraccionario.

    Causal: la señal de la vela i usa solo velas hasta i.
    No opera, no compra ni vende: solo clasifica cada vela.
    Las primeras 11 velas quedan sin señal (NaN) porque no hay
    12 velas para la ventana fraccionaria.
    """
    cierres = np.asarray(cierres, dtype=float)
    if len(cierres) < VENTANA:
        raise ValueError(f"El bot V12 necesita al menos {VENTANA} cierres, trae {len(cierres)}")
    if np.isnan(cierres).any() or not np.isfinite(cierres).all():
        raise ValueError("Los cierres no aceptan NaN ni infinitos")
    cae = backtest_dominancia(cierres)
    dominancia = np.asarray(cae["dominancia"], dtype=float)
    n = len(cierres)
    v_frac = np.full(n, np.nan)
    s_frac = np.full(n, np.nan)
    score = np.full(n, np.nan)
    senales: list[str] = []
    for i in range(n):
        if i < VENTANA - 1:
            senales.append("SIN DATOS — faltan 12 velas")
            continue
        r = velocidad_fraccionaria(cierres[i - VENTANA + 1 : i + 1])
        v_frac[i] = r["v_frac"]
        s_frac[i] = r["s_frac"]
        score[i] = PESO_AREA * float(dominancia[i]) + PESO_FRACCIONARIO * r["s_frac"]
        senales.append(clasificar_score(float(score[i])))
    conteo: dict[str, int] = {}
    for s in senales[VENTANA - 1 :]:
        conteo[s] = conteo.get(s, 0) + 1
    return {
        "cierres": cierres,
        "ema_rapida": cae["ema_rapida"],
        "ema_lenta": cae["ema_lenta"],
        "dominancia": dominancia,
        "v_frac": v_frac,
        "s_frac": s_frac,
        "score": score,
        "senales": senales,
        "conteo_senales": conteo,
        "n_evaluadas": int(n - VENTANA + 1),
        "alpha": float(ALPHA),
        "ventana": int(VENTANA),
    }
