"""Caso D — Derivada fraccionaria de la lámina de LiNeΔX.

Corre con:  python examples/derivada_fraccionaria.py
Genera en examples/salidas/:
  - grafica_derivada_fraccionaria.svg, tabla_derivada_fraccionaria.csv
  - grafica_seno_fraccionario.svg, tabla_seno_fraccionario.csv

Fuente: lámina 'Fractional Derivative' de LiNeΔX, guardada en
assets/imagenes/02-derivada-fraccionaria-linedeltax.jpg.
Ejemplo de la lámina: f(x) = x^2/2, con las 5 definiciones
(Lacroix, Liouville, Riemann-Liouville, Cauchy y Caputo) y la
visualización de D^alpha sin(x).

Sigue los mismos 5 pasos de la plantilla microMathematics:
intervalo -> función -> tabla -> análisis -> (sin proyección:
una derivada fraccionaria no se proyecta con un ajuste lineal).
"""
import csv
import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from graficas_micromathematics import (
    analizar,
    derivada_fraccionaria_seno,
    derivada_fraccionaria_xp,
    exportar_csv,
    graficar_svg,
    intervalo,
)

SALIDAS = Path(__file__).resolve().parent / "salidas"
SALIDAS.mkdir(exist_ok=True)


def caso_d_fraccionaria():
    print("=== D) Derivada fraccionaria de f(x) = x^2/2 en [0, 2] ===")
    print("Fórmula: D^alpha x^2 = Gamma(3)/Gamma(3-alpha) * x^(2-alpha),")
    print("así que D^alpha (x^2/2) = x^(2-alpha) / Gamma(3-alpha).")
    xs = intervalo(0, 2, 301)
    f = xs**2 / 2
    d_medio = np.array([derivada_fraccionaria_xp(float(x), 0.5, 2) / 2 for x in xs])
    d_uno = xs  # D^1 (x^2/2) = x, la derivada ordinaria
    # Verificación estilo Fuenlabrada: alpha = 0, 1 y 2 deben dar f, f' y f''.
    print(f"D^0 f(2) = {derivada_fraccionaria_xp(2.0, 0, 2) / 2:.6f} (exacto: f(2) = 2)")
    print(f"D^0.5 f(1) = {derivada_fraccionaria_xp(1.0, 0.5, 2) / 2:.6f} (exacto: 1/Gamma(2.5) = {1 / math.gamma(2.5):.6f})")
    print(f"D^0.5 f(2) = {derivada_fraccionaria_xp(2.0, 0.5, 2) / 2:.6f} (exacto: 2^1.5/Gamma(2.5) = {2**1.5 / math.gamma(2.5):.6f})")
    print(f"D^1 f(2) = {derivada_fraccionaria_xp(2.0, 1, 2) / 2:.6f} (exacto: f'(2) = 2)")
    print(f"D^2 f(2) = {derivada_fraccionaria_xp(2.0, 2, 2) / 2:.6f} (exacto: f''(2) = 1)")
    r = analizar(xs, d_medio)
    print(f"D^0.5 f: min {r['y_min']:.3f} | max {r['y_max']:.3f} en x=2 | media {r['media']:.4f}")
    print(f"Integral Simpson de D^0.5 f en [0, 2] = {r['integral_simpson']:.6f}")
    with (SALIDAS / "tabla_derivada_fraccionaria.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["x", "f(x) = x^2/2", "D^0.5 f(x)", "D^1 f(x) = x"])
        for x, y0, y05, y1 in zip(xs, f, d_medio, d_uno):
            w.writerow([f"{float(x):.6f}", f"{float(y0):.6f}", f"{float(y05):.6f}", f"{float(y1):.6f}"])
    graficar_svg(
        SALIDAS / "grafica_derivada_fraccionaria.svg",
        xs,
        [("f(x) = x^2/2", f), ("D^0.5 f(x)", d_medio), ("D^1 f(x) = x", d_uno)],
        "Derivada fraccionaria de f(x) = x^2/2 en [0, 2]",
    )
    print("-> tabla_derivada_fraccionaria.csv y grafica_derivada_fraccionaria.svg")


def caso_d_seno():
    print("\n=== D2) D^alpha sin(x) en [0, 2], como en la lámina ===")
    xs = intervalo(0, 2, 301)
    seno = np.sin(xs)
    d_medio = np.array([derivada_fraccionaria_seno(float(x), 0.5) for x in xs])
    print(f"D^0 sin(1) = {derivada_fraccionaria_seno(1.0, 0):.6f} (exacto: sin(1) = {math.sin(1):.6f})")
    print(f"D^0.5 sin(1) = {derivada_fraccionaria_seno(1.0, 0.5):.6f}")
    print(f"D^1 sin(1) = {derivada_fraccionaria_seno(1.0, 1):.6f} (exacto: cos(1) = {math.cos(1):.6f})")
    print("Advertencia: D^0.5 sin(x) queda entre sin(x) y cos(x); no es")
    print("ninguna de las dos, es el orden intermedio, como muestra la lámina.")
    exportar_csv(SALIDAS / "tabla_seno_fraccionario.csv", xs, d_medio, "D^0.5 sin(x)")
    graficar_svg(
        SALIDAS / "grafica_seno_fraccionario.svg",
        xs,
        [("sin(x)", seno), ("D^0.5 sin(x)", d_medio), ("cos(x) = D^1 sin(x)", np.cos(xs))],
        "D^alpha sin(x) en [0, 2]",
    )
    print("-> tabla_seno_fraccionario.csv y grafica_seno_fraccionario.svg")


if __name__ == "__main__":
    caso_d_fraccionaria()
    caso_d_seno()
    print(f"\nListo. Salidas en: {SALIDAS}")
