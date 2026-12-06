"""Ejemplo estándar de gráficas INNGENIUS — plantilla microMathematics.

Corre con:  python examples/graficas_estandar.py
Genera en examples/salidas/:
  - grafica_x2.svg, tabla_x2.csv
  - grafica_cos_taylor.svg, tabla_cos.csv
  - grafica_proyeccion.svg, tabla_datos.csv

Los 3 casos usan siempre los mismos 5 pasos:
intervalo -> función -> tabla -> análisis -> proyección.
"""
import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from graficas_micromathematics import (
    ajuste_lineal,
    analizar,
    derivada_numerica,
    error_taylor_cos,
    exportar_csv,
    graficar_svg,
    intervalo,
    mejor_ajuste,
    tabla,
    taylor_cos,
)

SALIDAS = Path(__file__).resolve().parent / "salidas"
SALIDAS.mkdir(exist_ok=True)


def caso_a_x2():
    print("=== A) f(x) = x^2 en [0, 2] ===")
    xs = intervalo(0, 2, 301)
    ys = xs**2
    print("Tabla (primeros 5):", tabla(lambda x: x**2, xs)[:5])
    r = analizar(xs, ys)
    print(f"Min {r['y_min']:.3f} en x={r['x_en_y_min']:.2f} | Max {r['y_max']:.3f} en x={r['x_en_y_max']:.2f}")
    print(f"Media {r['media']:.4f} | Integral Simpson {r['integral_simpson']:.6f} (exacta: 8/3 = {8/3:.6f})")
    print(f"f'(2) numérica = {derivada_numerica(lambda x: x**2, 2.0):.4f} (exacta: 4)")
    exportar_csv(SALIDAS / "tabla_x2.csv", xs, ys, "x^2")
    graficar_svg(SALIDAS / "grafica_x2.svg", xs, [("x^2", ys)], "f(x) = x^2 en [0, 2]")
    print("-> tabla_x2.csv y grafica_x2.svg")


def caso_b_cos_taylor():
    print("\n=== B) cos(x) vs Taylor, N=5, en [0, 2*pi] ===")
    xs = intervalo(0, 2 * math.pi, 301)
    ys = np.cos(xs)
    ys_t = np.array([taylor_cos(float(x), 5) for x in xs])
    err = error_taylor_cos(1.0, 5)
    print(f"Error Taylor en x=1, N=5: {err:.2e} | cos(1) = {math.cos(1):.6f}, Taylor = {taylor_cos(1.0, 5):.6f}")
    print(f"Error máximo en [0, 2pi] con N=5: {float(np.max(np.abs(ys - ys_t))):.4f} (Taylor solo es bueno cerca de 0)")
    exportar_csv(SALIDAS / "tabla_cos.csv", xs, ys, "cos(x)")
    graficar_svg(
        SALIDAS / "grafica_cos_taylor.svg",
        xs,
        [("cos(x)", ys), ("Taylor N=5", ys_t)],
        "cos(x) vs Taylor N=5",
    )
    print("-> tabla_cos.csv y grafica_cos_taylor.svg")


def caso_c_proyeccion():
    print("\n=== C) Datos y proyección ===")
    # Datos de ejemplo: x = 1..6, y crece casi lineal
    xs = np.array([1, 2, 3, 4, 5, 6], dtype=float)
    ys = np.array([3, 5, 7, 9, 11, 14], dtype=float)
    lineal = ajuste_lineal(xs, ys)
    mejor = mejor_ajuste(xs, ys)
    print(f"Ajuste lineal: {lineal['formula']}, R² = {lineal['r2']:.4f}")
    print(f"Mejor ajuste: {mejor['tipo']}, {mejor['formula']}, R² = {mejor['r2']:.4f}")
    for x_fut in (7, 8, 10):
        print(f"  Proyección en x={x_fut}: lineal {lineal['proyectar'](x_fut):.2f} | mejor {mejor['proyectar'](x_fut):.2f}")
    xs_proy = np.array([6, 7, 8, 10], dtype=float)
    ys_proy = np.array([mejor["proyectar"](float(x)) for x in xs_proy])
    exportar_csv(SALIDAS / "tabla_datos.csv", xs, ys, "y")
    graficar_svg(
        SALIDAS / "grafica_proyeccion.svg",
        xs,
        [("datos", ys)],
        "Datos y proyección",
        proyeccion=("proyección", xs_proy, ys_proy),
    )
    print("-> tabla_datos.csv y grafica_proyeccion.svg")


if __name__ == "__main__":
    caso_a_x2()
    caso_b_cos_taylor()
    caso_c_proyeccion()
    print(f"\nListo. Salidas en: {SALIDAS}")
