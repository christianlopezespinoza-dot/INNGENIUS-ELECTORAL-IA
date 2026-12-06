"""Caso J — Caputo vs Riemann-Liouville: dónde difieren.

Fuente: lámina 'Fractional Derivative — Definiciones Verificadas • LiNeΔX',
``assets/imagenes/02-derivada-fraccionaria-linedeltax.jpg``, Sección 2,
"Cinco Definiciones Correctas (100% Verificadas)":
  1. Lacroix (derivada entera), 2. Liouville (potencias negativas),
  3. Riemann-Liouville, 4. Cauchy (integral fraccionaria, ν < 0),
  5. Caputo.

Los casos D e I solo usaron una fórmula, D^α x^p, que es la misma para
Riemann-Liouville y Caputo cuando f(0) = 0 y f'(0) = 0 (caso de x²/2 y
de sin(x)). Por eso nunca se vio la diferencia. Este caso la programa:
con f(x) = 1 + x²/2, que tiene f(0) = 1, las dos definiciones difieren
exactamente en el término de la constante.

Para 0 < α < 1, con límite inferior 0:

    D^α_RL f(x) = D^α_C f(x) + f(0) · x^(-α) / Γ(1-α).

Es decir: Caputo deriva primero y luego integra (f' = 0 para una
constante, así que la constante desaparece), y Riemann-Liouville
integra primero y luego deriva (la constante deja x^(-α)/Γ(1-α)).
En α = 0 ambas dan f y en α = 1 ambas dan f'; la diferencia solo
existe para órdenes fraccionarios, y diverge en x = 0 para RL.

Límite honesto (definición 2, Liouville): la fórmula de la lámina para
potencias negativas, D^α x^(-2), no se puede aplicar con la regla de Γ
directa: Γ(-2+1) = Γ(-1) es un polo, y la integral ∫₀ˣ (x-τ)^... τ^(-2)
dτ diverge en τ = 0. Con límite inferior 0, D^α x^(-2) no existe como
integral ordinaria. Por eso no se programa como curva: queda como
advertencia, no como número.
"""
from __future__ import annotations

import math

from integral_fraccionaria import d_alpha_seno_rl


def caputo_x2_medio(x: float, alpha: float) -> float:
    """D^α de Caputo de f(x) = x²/2, para 0 <= α <= 2 y x >= 0.

    D^α_C (x²/2) = x^(2-α) / Γ(3-α): coincide con Riemann-Liouville
    porque f(0) = 0 y f'(0) = 0. En α = 0 da x²/2, en α = 1 da x,
    en α = 2 da 1.
    """
    if x < 0:
        raise ValueError("x debe ser >= 0")
    if not 0 <= alpha <= 2:
        raise ValueError("alpha debe estar en [0, 2] para Caputo de x²/2")
    exponente = 2 - alpha
    if x == 0:
        if exponente > 0:
            return 0.0
        return float(1.0 / math.gamma(3 - alpha))
    return float(x**exponente / math.gamma(3 - alpha))


def rl_constante(x: float, alpha: float, c: float = 1.0) -> float:
    """D^α de Riemann-Liouville de la constante c, para 0 <= α <= 1.

    D^α_RL c = c · x^(-α) / Γ(1-α). En α = 0 da c y en α = 1 da 0
    (la derivada ordinaria de una constante). Para α > 0 diverge
    en x = 0, por eso se exige x > 0.
    """
    if not 0 <= alpha <= 1:
        raise ValueError("alpha debe estar en [0, 1] para la constante")
    if alpha == 0:
        return float(c)
    if alpha == 1:
        return 0.0
    if x <= 0:
        raise ValueError("x debe ser > 0 para D^α de una constante con α > 0")
    return float(c * x**(-alpha) / math.gamma(1 - alpha))


def caputo_uno_mas_x2_medio(x: float, alpha: float) -> float:
    """D^α de Caputo de f(x) = 1 + x²/2, para 0 <= α <= 2.

    Para α > 0 la constante desaparece en Caputo (f' = 0): es igual a
    caputo_x2_medio(x, alpha). En α = 0, D^0 f = f, así que da
    1 + x²/2 completa.
    """
    if alpha == 0:
        return float(1.0 + x**2 / 2)
    return caputo_x2_medio(x, alpha)


def rl_uno_mas_x2_medio(x: float, alpha: float) -> float:
    """D^α de Riemann-Liouville de f(x) = 1 + x²/2, para 0 <= α <= 1.

    RL = Caputo + término de la constante: x^(2-α)/Γ(3-α)
    + x^(-α)/Γ(1-α). En α = 0 da 1 + x²/2 y en α = 1 da x.
    """
    if not 0 <= alpha <= 1:
        raise ValueError("alpha debe estar en [0, 1] para RL de 1 + x²/2")
    return float(caputo_x2_medio(x, alpha) + rl_constante(x, alpha, 1.0))


def diferencia_rl_caputo(x: float, alpha: float, f0: float = 1.0) -> float:
    """RL menos Caputo: f(0) · x^(-α) / Γ(1-α), para 0 <= α <= 1.

    Solo depende de f(0), no del resto de la función. Si f(0) = 0
    (x²/2, sin(x)), la diferencia es cero y ambas coinciden.
    """
    return float(rl_constante(x, alpha, f0))


def rl_seno_mas_uno(x: float, alpha: float) -> float:
    """D^α de Riemann-Liouville de g(x) = 1 + sin(x), para 0 <= α <= 1.

    RL = D^α_RL sin(x) (serie término a término, límite 0) más el
    término de la constante 1: x^(-α)/Γ(1-α).
    """
    if not 0 <= alpha <= 1:
        raise ValueError("alpha debe estar en [0, 1] para RL de 1 + sin(x)")
    return float(d_alpha_seno_rl(x, alpha) + rl_constante(x, alpha, 1.0))


def caputo_seno_mas_uno(x: float, alpha: float) -> float:
    """D^α de Caputo de g(x) = 1 + sin(x), para 0 <= α <= 1.

    La constante desaparece y sin(0) = 0, así que para α > 0 es igual a
    D^α_RL sin(x) por la serie término a término. En α = 0, D^0 g = g,
    así que da 1 + sin(x).
    """
    if not 0 <= alpha <= 1:
        raise ValueError("alpha debe estar en [0, 1] para Caputo de 1 + sin(x)")
    if alpha == 0:
        return float(1.0 + math.sin(x))
    return float(d_alpha_seno_rl(x, alpha))


def resumen_caputo_vs_rl() -> dict:
    """Números clave del caso, ya calculados."""
    return {
        "caputo_f_1": caputo_uno_mas_x2_medio(1.0, 0.5),
        "rl_f_1": rl_uno_mas_x2_medio(1.0, 0.5),
        "diferencia_f_1": diferencia_rl_caputo(1.0, 0.5),
        "caputo_f_2": caputo_uno_mas_x2_medio(2.0, 0.5),
        "rl_f_2": rl_uno_mas_x2_medio(2.0, 0.5),
        "diferencia_f_2": diferencia_rl_caputo(2.0, 0.5),
        "caputo_seno_1": caputo_seno_mas_uno(1.0, 0.5),
        "rl_seno_1": rl_seno_mas_uno(1.0, 0.5),
        "diferencia_seno_1": diferencia_rl_caputo(1.0, 0.5),
        "uno_sobre_raiz_pi": 1.0 / math.sqrt(math.pi),
    }
