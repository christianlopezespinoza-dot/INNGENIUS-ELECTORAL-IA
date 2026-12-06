"""Fórmulas de la Serie Fuenlabrada, McGraw-Hill.
ISBN 970104706-0, Cálculo integral.
"""
import math


def diferencial(f_prima: float, dx: float) -> float:
    """dy = f'(x) * dx"""
    return f_prima * dx


def antiderivada_potencia(n: int) -> str:
    """∫ x^n dx = x^(n+1)/(n+1) + C, para n != -1"""
    if n == -1:
        return "ln|x| + C"
    return f"x^{n + 1}/{n + 1} + C"


def integral_definida_x2(a: float, b: float) -> float:
    """∫_a^b x^2 dx = (b^3 - a^3) / 3. Ejemplo: de 0 a 2 = 8/3 = 2.667"""
    return (b**3 - a**3) / 3


def integral_por_partes_ejemplo() -> str:
    """∫ x*e^x dx = e^x * (x - 1) + C"""
    return "e^x * (x - 1) + C"


FORMULAS_INMEDIATAS = {
    "∫ dx": "x + C",
    "∫ x^n dx": "x^(n+1)/(n+1) + C",
    "∫ 1/x dx": "ln|x| + C",
    "∫ e^x dx": "e^x + C",
    "∫ sen x dx": "-cos x + C",
    "∫ cos x dx": "sen x + C",
    "∫ sec^2 x dx": "tan x + C",
}
