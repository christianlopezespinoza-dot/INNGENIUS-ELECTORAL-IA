"""Caso L — Tabla histórica corregida y seno fraccionario con leyenda correcta.

Fuente: lámina 'Fractional Derivative — Definiciones Verificadas • LiNeΔX',
``assets/imagenes/02-derivada-fraccionaria-linedeltax.jpg``.
La descripción que Christian pasó el 2026-12-06 (y la transcripción de la
lámina) deja ver lo que faltaba por corregir, después de los casos D, I y J:

  1. Nombres mal escritos por la IA que generó la imagen: "Laprôix" es
     Lacroix y "Léonville" es Liouville.
  2. A la fórmula de Cauchy le falta el signo de integral ∫ en la imagen,
     y el denominador que se lee, Γ(-α), no corresponde a una integral de
     orden ν > 0: la forma correcta es 1/Γ(ν) ∫.
  3. La fila de Laurent trae símbolos faltantes o deformados: la fórmula
     completa es la de Cauchy para funciones analíticas, con contorno.
  4. La gráfica derecha de D^α sin(x) tiene las etiquetas invertidas:
     la curva que en x = 0 vale 1 es α = 1 (cos), no α = 0, y la que en
     x = 0 vale 0 es α = 0 (sin), no α = 1.
  5. La fase sin(x + α·π/2) de la Sección 3 no es la derivada de
     Riemann-Liouville con límite inferior 0: en x = 0 da sin(α·π/2),
     mientras que la RL da 0 para α < 1. Ya se midió en el Caso I para
     α negativos; aquí queda medida también para α = 0.5 en x = 0.

Este caso programa la tabla corregida, con una verificación numérica por
definición, y la gráfica del seno en [0, 10] — el intervalo de la gráfica
derecha de la lámina — con las etiquetas correctas.

Fórmulas corregidas (ν, α son el orden; m es entero, n-1 < α < n):

  Lacroix (1819):
      D^ν x^m = Γ(m+1)/Γ(m+1-ν) · x^(m-ν),   m entero positivo, ν < m+1.
  Liouville (1832), exponenciales:
      D^α e^(a·x) = a^α · e^(a·x),   a > 0.
  Liouville (1832), potencias negativas:
      D^ν x^(-a) = (-1)^ν · Γ(a+ν)/Γ(a) · x^(-a-ν),   a > 0.
      Para ν fraccionario (-1)^ν es complejo: no hay curva real.
  Laurent (1884), por la fórmula integral de Cauchy:
      _c D^ν f(x) = Γ(ν+1)/(2πi) ∮_C f(z)/(z-x)^(ν+1) dz,
      y la integración de orden ν > 0:
      _c D^(-ν) f(x) = 1/Γ(ν) ∫_c^x (x-t)^(ν-1) f(t) dt.
      Para potencias coincide con Lacroix, por eso se verifica con ella.
  Cauchy / Riemann-Liouville, integral de orden ν > 0:
      I^ν f(x) = 1/Γ(ν) ∫_a^x (x-t)^(ν-1) f(t) dt.
      Para f(x) = x²/2: I^ν f(x) = x^(2+ν)/Γ(3+ν).
  Caputo (1967):
      D^α_C f(t) = 1/Γ(m-α) ∫_a^t f^(m)(τ)/(t-τ)^(α+1-m) dτ.
      En la imagen era la fórmula mejor conservada; se confirma, no se
      cambia. Verificada en el Caso J.
"""
from __future__ import annotations

import cmath
import math

import numpy as np

from graficas_micromathematics import derivada_fraccionaria_seno, integral_simpson
from integral_fraccionaria import d_alpha_seno_fase, d_alpha_seno_rl

# La tabla corregida, como datos: nombre, año, error en la lámina, fórmula.
TABLA_CORREGIDA = [
    {
        "autor": "Lacroix",
        "anio": 1819,
        "error_en_lamina": "Escrito 'Laprôix'.",
        "formula": "D^nu x^m = Gamma(m+1)/Gamma(m+1-nu) * x^(m-nu)",
        "estado": "Verificada: D^0.5 x en x=1 da 1.128379167.",
    },
    {
        "autor": "Liouville",
        "anio": 1832,
        "error_en_lamina": "Escrito 'Léonville'.",
        "formula": "D^alpha e^(a*x) = a^alpha * e^(a*x); "
        "D^nu x^(-a) = (-1)^nu * Gamma(a+nu)/Gamma(a) * x^(-a-nu)",
        "estado": "Verificada en exponenciales y en nu entero; "
        "en nu=0.5 la potencia negativa es compleja, sin curva real.",
    },
    {
        "autor": "Laurent",
        "anio": 1884,
        "error_en_lamina": "Símbolos faltantes o deformados en la fila.",
        "formula": "_c D^nu f(x) = Gamma(nu+1)/(2*pi*i) * integral_C "
        "f(z)/(z-x)^(nu+1) dz",
        "estado": "Verificada en potencias: coincide con Lacroix.",
    },
    {
        "autor": "Cauchy",
        "anio": 1823,
        "error_en_lamina": "Falta el signo de integral; el denominador "
        "Gamma(-alpha) no corresponde a una integral de orden nu > 0.",
        "formula": "I^nu f(x) = 1/Gamma(nu) * integral_a^x "
        "(x-t)^(nu-1) * f(t) dt, nu > 0",
        "estado": "Verificada: I^1 (x^2/2) en x=2 da 4/3; "
        "I^2 da 2/3, también por Simpson.",
    },
    {
        "autor": "Caputo",
        "anio": 1967,
        "error_en_lamina": "Ninguno: era la fórmula mejor conservada.",
        "formula": "D^alpha_C f(t) = 1/Gamma(m-alpha) * integral_a^t "
        "f^(m)(tau)/(t-tau)^(alpha+1-m) dtau",
        "estado": "Confirmada sin cambios; ver Caso J.",
    },
]


def lacroix_potencia(x: float, m: int, nu: float) -> float:
    """D^ν de x^m por Lacroix (1819), para x >= 0, m entero positivo.

    D^ν x^m = Γ(m+1)/Γ(m+1-ν) · x^(m-ν), con ν < m+1.
    Controles: ν = 0 recupera x^m; ν = 1 da m·x^(m-1).
    En m = 1, ν = 0.5: D^0.5 x = 2·√x/√π; en x = 1 da 1.128379167.
    """
    if x < 0:
        raise ValueError("x debe ser >= 0")
    if not isinstance(m, int) or isinstance(m, bool) or m <= 0:
        raise ValueError("m debe ser un entero positivo")
    if not nu < m + 1:
        raise ValueError(f"nu debe ser < {m + 1} para m = {m}")
    exponente = m - nu
    if x == 0:
        if exponente > 0:
            return 0.0
        return float(math.gamma(m + 1) / math.gamma(m + 1 - nu))
    return float(math.gamma(m + 1) / math.gamma(m + 1 - nu) * x**exponente)


def laurent_potencia(x: float, m: int, nu: float) -> float:
    """D^ν de x^m por Laurent (1884), en su caso real de potencias.

    Laurent justifica la derivada fraccionaria con la fórmula integral
    de Cauchy en el plano complejo. Para potencias, esa justificación
    da exactamente la regla de Lacroix, así que la verificación numérica
    es la misma: D^ν x^m = Γ(m+1)/Γ(m+1-ν) · x^(m-ν).
    """
    return lacroix_potencia(x, m, nu)


def liouville_exponencial(a: float, x: float, alpha: float) -> float:
    """D^α de e^(a·x) por Liouville (1832), primera definición, a > 0.

    D^α e^(a·x) = a^α · e^(a·x).
    Controles: α = 0 recupera e^(a·x); α = 1 da a·e^(a·x).
    En a = 1, α = 0.5, x = 1 da e = 2.718281828; en a = 2 da
    √2·e² = 10.449703348.
    """
    if a <= 0:
        raise ValueError("a debe ser > 0 para la exponencial de Liouville")
    return float(a**alpha * math.exp(a * x))


def liouville_potencia_negativa(x: float, a: float, nu: float) -> complex:
    """D^ν de x^(-a) por Liouville (1832), segunda definición, a > 0, x > 0.

    D^ν x^(-a) = (-1)^ν · Γ(a+ν)/Γ(a) · x^(-a-ν).
    Para ν entero es real y coincide con la derivada ordinaria:
    a = 2, ν = 1 da -2·x^(-3); ν = 2 da 6·x^(-4).
    Para ν = 0.5, (-1)^0.5 = i y el resultado es imaginario puro:
    a = 2, x = 1 da 1.329340388·i. Por eso no hay curva real que
    graficar para órdenes fraccionarios: queda como advertencia,
    no como número real.
    """
    if x <= 0:
        raise ValueError("x debe ser > 0 para x^(-a) de Liouville")
    if a <= 0:
        raise ValueError("a debe ser > 0 para x^(-a) de Liouville")
    return complex(
        ((-1) ** nu) * math.gamma(a + nu) / math.gamma(a) * x ** (-a - nu)
    )


def cauchy_integral_x2_medio(x: float, nu: float) -> float:
    """Integral fraccionaria I^ν de f(x) = x²/2, por Cauchy, ν >= 0, x >= 0.

    I^ν f(x) = 1/Γ(ν) ∫₀ˣ (x-t)^(ν-1) f(t) dt = x^(2+ν)/Γ(3+ν).
    Es D^(-ν) f: ν = 1 da x³/6 (en x = 2, 4/3); ν = 2 da x⁴/24
    (en x = 2, 2/3); ν = 0.5 da 1.702153730 en x = 2 (Caso I).
    """
    if x < 0:
        raise ValueError("x debe ser >= 0")
    if nu < 0:
        raise ValueError("nu debe ser >= 0 para la integral de Cauchy")
    if x == 0:
        return 0.0 if nu > -2 else float(1.0 / math.gamma(3 + nu))
    return float(x ** (2 + nu) / math.gamma(3 + nu))


def cauchy_integral_simpson(x: float, nu: float, n_puntos: int = 2001) -> float:
    """I^ν de f(x) = x²/2 por Simpson directo, solo para ν = 1 o ν = 2.

    Para ν >= 1 el núcleo (x-t)^(ν-1) no es singular en t = x, así que
    Simpson numérico verifica la fórmula analítica. Para ν = 0.5 el
    núcleo diverge en t = x y Simpson directo no sirve: ahí manda la
    fórmula analítica de cauchy_integral_x2_medio.
    """
    if x <= 0:
        raise ValueError("x debe ser > 0 para la integral numérica de Cauchy")
    if nu not in (1.0, 2.0):
        raise ValueError("Simpson directo solo se usa con nu = 1 o nu = 2")
    ts = np.linspace(0.0, x, n_puntos)
    ys = np.array([(x - float(t)) ** (nu - 1) * (float(t) ** 2 / 2) for t in ts])
    dx = float(ts[1] - ts[0])
    return float(integral_simpson(ys, dx) / math.gamma(nu))


def seno_rl(x: float, alpha: float, n_terminos: int = 40) -> float:
    """D^α de sin(x) por serie de Riemann-Liouville, límite inferior 0.

    Serie término a término, con 40 términos para que sea estable
    hasta x = 10, el intervalo de la gráfica derecha de la lámina.
    En x = 0: α = 0 y α = 0.5 dan 0; α = 1 da 1 (cos(0)).
    En x = π/2: α = 0 da 1; α = 0.5 da 0.619792030; α = 1 da 0.
    """
    if x < 0:
        raise ValueError("x debe ser >= 0")
    if not 0 <= alpha <= 1:
        raise ValueError("alpha debe estar en [0, 1] para el seno corregido")
    return float(derivada_fraccionaria_seno(x, alpha, n_terminos))


def seno_fase(x: float, alpha: float) -> float:
    """Fórmula de la lámina, Sección 3: sin(x + α·π/2), límite -∞.

    Se incluye para medir cuánto se equivoca en x = 0 con límite 0:
    en x = 0, α = 0.5 da sin(π/4) = 0.707106781, mientras que la
    serie RL da 0. La diferencia es 0.707106781, no un redondeo.
    """
    return float(d_alpha_seno_fase(x, alpha))


def diferencia_fase_rl_seno_cero(alpha: float) -> float:
    """Fase menos RL en x = 0.

    Para α < 1 la RL en 0 es 0 y la diferencia es sin(α·π/2); en
    α = 1 ambas dan 1 y la diferencia es 0.
    """
    return float(seno_fase(0.0, alpha) - seno_rl(0.0, alpha))


def resumen_tabla_corregida() -> dict:
    """Números clave del caso, ya calculados."""
    return {
        "lacroix_d_medio_x_1": lacroix_potencia(1.0, 1, 0.5),
        "lacroix_d_medio_x_4": lacroix_potencia(4.0, 1, 0.5),
        "lacroix_d_medio_f_1": lacroix_potencia(1.0, 2, 0.5) / 2,
        "liouville_exp_1_1": liouville_exponencial(1.0, 1.0, 0.5),
        "liouville_exp_2_1": liouville_exponencial(2.0, 1.0, 0.5),
        "liouville_neg_nu1_1": liouville_potencia_negativa(1.0, 2.0, 1.0),
        "liouville_neg_nu2_1": liouville_potencia_negativa(1.0, 2.0, 2.0),
        "liouville_neg_nu_medio_1": liouville_potencia_negativa(1.0, 2.0, 0.5),
        "cauchy_i1_f_2": cauchy_integral_x2_medio(2.0, 1.0),
        "cauchy_i2_f_2": cauchy_integral_x2_medio(2.0, 2.0),
        "cauchy_i_medio_f_2": cauchy_integral_x2_medio(2.0, 0.5),
        "seno_rl_0_a0": seno_rl(0.0, 0.0),
        "seno_rl_0_a_medio": seno_rl(0.0, 0.5),
        "seno_rl_0_a1": seno_rl(0.0, 1.0),
        "seno_rl_pi_medio_a_medio": seno_rl(math.pi / 2, 0.5),
        "fase_0_a_medio": seno_fase(0.0, 0.5),
        "diferencia_fase_rl_0_a_medio": diferencia_fase_rl_seno_cero(0.5),
    }
