"""Ejemplo — Diferenciales de orden superior.

Corre con:  python examples/diferenciales.py
Genera en examples/salidas/:
  - tabla_diferenciales.csv, grafica_diferenciales.svg

Ejemplo del libro (página escaneada que compartió Christian,
OCR limpiado): y = 4x^5 - 5x^2 - 1, con dx fijo.
  dy  = (20x^4 - 10x) dx
  d2y = (80x^3 - 10) dx^2
  d3y = 240x^2 dx^3

Sigue los 5 pasos de la plantilla microMathematics:
intervalo -> función -> tabla -> análisis -> gráfica.
"""
import csv
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from diferenciales import (
    EJEMPLO_COEFS,
    derivada_en,
    diferenciales_ejemplo,
    polinomio_a_texto,
)
from graficas_micromathematics import (
    analizar,
    graficar_svg,
    integral_simpson,
    intervalo,
)

SALIDAS = Path(__file__).resolve().parent / "salidas"
SALIDAS.mkdir(exist_ok=True)


def caso_diferenciales():
    print("=== Diferenciales de orden superior: y = 4x^5 - 5x^2 - 1 ===")
    print("Con dx fijo: dy = f'(x) dx, d2y = f''(x) dx^2, d3y = f'''(x) dx^3.")
    print(f"y  = {polinomio_a_texto(EJEMPLO_COEFS)}")
    print("y'  = 20x^4 - 10x")
    print("y'' = 80x^3 - 10")
    print("y''' = 240x^2")
    for x in (1, 2):
        r = diferenciales_ejemplo(x, dx=1.0)
        print(f"\nEn x={x}, con dx=1:")
        print(f"  y = {r['y']:.0f} | dy = {r['dy']:.0f} | d2y = {r['d2y']:.0f} | d3y = {r['d3y']:.0f}")
    r = diferenciales_ejemplo(1, dx=0.1)
    print(f"\nEn x=1, con dx=0.1 (la diferencial escala con dx^n):")
    print(f"  dy = {r['dy']:.4f} | d2y = {r['d2y']:.4f} | d3y = {r['d3y']:.4f}")

    # Plantilla en 5 pasos, en [0, 2].
    xs = intervalo(0, 2, 301)
    f = np.array([derivada_en(EJEMPLO_COEFS, float(x), 0) for x in xs])
    f1 = np.array([derivada_en(EJEMPLO_COEFS, float(x), 1) for x in xs])
    f2 = np.array([derivada_en(EJEMPLO_COEFS, float(x), 2) for x in xs])
    f3 = np.array([derivada_en(EJEMPLO_COEFS, float(x), 3) for x in xs])
    dx = float(xs[1] - xs[0])
    # Control: integral de f''' en [0, 2] = f''(2) - f''(0) = 630 - (-10) = 640.
    print(f"\nIntegral Simpson de f'''(x) en [0, 2] = {integral_simpson(f3, dx):.6f} (exacto: 640)")
    print(f"f''': min {analizar(xs, f3)['y_min']:.0f} | max {analizar(xs, f3)['y_max']:.0f} en x=2")
    with (SALIDAS / "tabla_diferenciales.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["x", "y", "y' (dy, dx=1)", "y'' (d2y, dx=1)", "y''' (d3y, dx=1)"])
        for x, y0, y1, y2, y3 in zip(xs, f, f1, f2, f3):
            w.writerow([f"{float(x):.6f}", f"{float(y0):.6f}", f"{float(y1):.6f}", f"{float(y2):.6f}", f"{float(y3):.6f}"])
    graficar_svg(
        SALIDAS / "grafica_diferenciales.svg",
        xs,
        [("y", f), ("y'", f1), ("y''", f2), ("y'''", f3)],
        "Diferenciales de y = 4x^5 - 5x^2 - 1 en [0, 2] (dx = 1)",
    )
    print("-> tabla_diferenciales.csv y grafica_diferenciales.svg")


if __name__ == "__main__":
    caso_diferenciales()
