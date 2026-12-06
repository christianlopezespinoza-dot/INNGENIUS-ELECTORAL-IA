"""Caso I — Integral fraccionaria: los α negativos de la lámina de LiNeΔX.

Fuente: lámina 'Fractional Derivative — Definiciones Verificadas • LiNeΔX',
``assets/imagenes/02-derivada-fraccionaria-linedeltax.jpg``.
Sección 2, gráfica 'Comportamiento de D^α(x²/2) para α = 1, 0.5, 0, -0.5, -1':
el Caso D solo programó α en [0, 2]; los α negativos (-0.5 y -1) son
integrales fraccionarias (definición 4, Cauchy, para ν < 0) y no estaban
programados. Sección 3: D^α sin(x) = sin(x + α·π/2).

Fórmulas, con f(x) = x²/2 y m = 2:

    D^α f(x) = x^(2-α) / Γ(3-α),   para -1 <= α <= 2.

Controles:
- α = -1: x³/6, que es ∫₀ˣ f(t) dt. En x = 2 da 4/3, igual que la
  integral Simpson de f en [0, 2].
- α = -0.5: x^2.5/Γ(3.5). En x = 1 da 1/Γ(3.5) = 0.300901111;
  en x = 2 da 1.702153730, que es también ∫₀² D^0.5 f.
- Composición: D^0.5(D^-0.5 f) = f, porque las potencias se componen
  con la regla de Γ.

Corrección honesta a la lámina (Sección 3): D^α sin(x) = sin(x + α·π/2)
vale con límite inferior -∞ (derivada de Liouville/Weyl). Con límite
inferior 0, que es lo que usa la serie término a término (Riemann-Liouville),
D^-1 sin(x) = 1 - cos(x), no -cos(x): difiere en 1, la constante de la
integral desde 0. En x = 1: RL da 0.459697694 y la fase da -0.540302306.
"""
from __future__ import annotations

import math

ALPHAS_GRAFICA = (1.0, 0.5, 0.0, -0.5, -1.0)


def d_alpha_x2_medio(x: float, alpha: float) -> float:
    """D^α de f(x) = x²/2, para -1 <= α <= 2 y x >= 0.

    D^α f(x) = x^(2-α) / Γ(3-α).
    """
    if x < 0:
        raise ValueError("x debe ser >= 0")
    if not -1 <= alpha <= 2:
        raise ValueError("alpha debe estar en [-1, 2] para f(x) = x²/2")
    exponente = 2 - alpha
    if x == 0:
        if exponente > 0:
            return 0.0
        return float(1.0 / math.gamma(3 - alpha))
    return float(x**exponente / math.gamma(3 - alpha))


def d_alpha_seno_rl(x: float, alpha: float, n_terminos: int = 40) -> float:
    """D^α de sin(x) por serie término a término, límite inferior 0.

    D^α sin(x) = Σ (-1)^n · x^(2n+1-α) / Γ(2n+2-α).
    Para α = -1 da 1 - cos(x); para α = 0 da sin(x); para α = 1 da cos(x).
    Requiere -1 <= α <= 2 y x >= 0.
    """
    if x < 0:
        raise ValueError("x debe ser >= 0")
    if not -1 <= alpha <= 2:
        raise ValueError("alpha debe estar en [-1, 2] para sin(x)")
    total = 0.0
    for n in range(n_terminos):
        total += ((-1) ** n) * x ** (2 * n + 1 - alpha) / math.gamma(2 * n + 2 - alpha)
    return float(total)


def d_alpha_seno_fase(x: float, alpha: float) -> float:
    """Fórmula de la lámina, Sección 3: D^α sin(x) = sin(x + α·π/2).

    Vale con límite inferior -∞, no con límite 0. Se incluye para
    comparar con la serie de Riemann-Liouville y medir la diferencia.
    """
    return float(math.sin(x + alpha * math.pi / 2))


def diferencia_fase_rl_seno(x: float, alpha: float) -> float:
    """Fase (lámina) menos serie RL, para sin(x) en x con orden α."""
    return float(d_alpha_seno_fase(x, alpha) - d_alpha_seno_rl(x, alpha))


def resumen_integral_fraccionaria() -> dict:
    """Números clave del caso, ya calculados."""
    return {
        "d_menos_uno_f_1": d_alpha_x2_medio(1.0, -1.0),
        "d_menos_uno_f_2": d_alpha_x2_medio(2.0, -1.0),
        "d_menos_medio_f_1": d_alpha_x2_medio(1.0, -0.5),
        "d_menos_medio_f_2": d_alpha_x2_medio(2.0, -0.5),
        "d_menos_uno_seno_1": d_alpha_seno_rl(1.0, -1.0),
        "d_menos_medio_seno_1": d_alpha_seno_rl(1.0, -0.5),
        "fase_menos_uno_seno_1": d_alpha_seno_fase(1.0, -1.0),
        "diferencia_fase_rl_menos_uno_1": diferencia_fase_rl_seno(1.0, -1.0),
    }
