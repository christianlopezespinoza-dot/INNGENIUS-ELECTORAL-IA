"""Caso I — Integral fraccionaria: los α negativos de la lámina de LiNeΔX.

Corre con:  python examples/integral_fraccionaria.py
Genera en examples/salidas/:
  - tabla_integral_fraccionaria.csv, grafica_integral_fraccionaria.svg

Fuente: lámina 'Fractional Derivative' (assets/imagenes/02-...jpg),
Sección 2: D^α(x²/2) para α = 1, 0.5, 0, -0.5, -1, en x de 0 a 8.
El Caso D solo cubría α >= 0; aquí se programan α = -0.5 y α = -1,
que son integrales fraccionarias (Cauchy, ν < 0).

Sigue los 5 pasos de la plantilla microMathematics:
intervalo -> función -> tabla -> análisis -> gráfica.
Control: la integral Simpson de f en [0, 2] es 4/3, igual a D^-1 f(2);
la derivada numérica de D^-1 f en x=2 es f(2) = 2; y el ajuste lineal
de la curva α = 1 (que es f'(x) = x) recupera y = x con R² = 1.0.
Límite: la fórmula D^α sin(x) = sin(x + α·π/2) de la Sección 3 vale
con límite inferior -∞; con límite 0, D^-1 sin(x) = 1 - cos(x),
difiere en 1. Ver docs/INTEGRAL_FRACCIONARIA.md.
"""
import csv
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from graficas_micromathematics import (
    ajuste_lineal,
    analizar,
    derivada_numerica,
    graficar_svg,
    integral_simpson,
    intervalo,
)
from integral_fraccionaria import (
    ALPHAS_GRAFICA,
    d_alpha_seno_rl,
    d_alpha_x2_medio,
    diferencia_fase_rl_seno,
    resumen_integral_fraccionaria,
)

SALIDAS = Path(__file__).resolve().parent / "salidas"
SALIDAS.mkdir(exist_ok=True)


def caso_integral_fraccionaria():
    r = resumen_integral_fraccionaria()
    print("=== I) Integral fraccionaria — α negativos de la lámina LiNeΔX ===")
    print(f"D^-1 f(1) = 1/6 = {r['d_menos_uno_f_1']:.9f} | D^-1 f(2) = 4/3 = {r['d_menos_uno_f_2']:.9f}")
    print(f"D^-0.5 f(1) = 1/Γ(3.5) = {r['d_menos_medio_f_1']:.9f} | D^-0.5 f(2) = {r['d_menos_medio_f_2']:.9f}")
    print(f"D^-1 sin(1) = 1 - cos(1) = {r['d_menos_uno_seno_1']:.9f} | D^-0.5 sin(1) = {r['d_menos_medio_seno_1']:.9f}")
    print(f"Fase de la lámina D^-1 sin(1) = -cos(1) = {r['fase_menos_uno_seno_1']:.9f} "
          f"| diferencia fase - RL = {r['diferencia_fase_rl_menos_uno_1']:.9f} (difiere en 1)")
    print("Límite: la fase sin(x + απ/2) vale con límite -∞; con límite 0, D^-1 sin = 1 - cos.")

    # Plantilla en 5 pasos, en [0, 8] como la gráfica de la Sección 2.
    xs = intervalo(0, 8, 501)
    series = []
    for alpha in ALPHAS_GRAFICA:
        ys = np.array([d_alpha_x2_medio(float(x), alpha) for x in xs])
        series.append((f"α = {alpha:g}", ys))
    ys_f = np.array([float(x) ** 2 / 2 for x in xs])
    xs2 = intervalo(0, 2, 501)
    ys2 = np.array([float(x) ** 2 / 2 for x in xs2])
    dx2 = float(xs2[1] - xs2[0])
    print(f"\nIntegral Simpson de f en [0, 2] = {integral_simpson(ys2, dx2):.9f} (exacto: 4/3 = D^-1 f(2))")
    print(f"Derivada numérica de D^-1 f en x=2 = {derivada_numerica(lambda t: d_alpha_x2_medio(t, -1.0), 2.0):.9f} (exacto: f(2) = 2)")
    print(f"D^-1 f en x=8 = {d_alpha_x2_medio(8.0, -1.0):.9f} (512/6) | D^-0.5 f en x=8 = {d_alpha_x2_medio(8.0, -0.5):.9f}")
    print(f"f: min {analizar(xs, ys_f)['y_min']:.2f} | max {analizar(xs, ys_f)['y_max']:.2f} en x=8")
    ajuste = ajuste_lineal(xs, series[0][1])
    print(f"Ajuste lineal de la curva α = 1 (f' = x): {ajuste['formula']}, R² = {ajuste['r2']:.4f}")
    with (SALIDAS / "tabla_integral_fraccionaria.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["x"] + [f"D^α f, α = {a:g}" for a in ALPHAS_GRAFICA])
        for i, x in enumerate(xs):
            w.writerow([f"{float(x):.6f}"] + [f"{float(s[1][i]):.6f}" for s in series])
    graficar_svg(
        SALIDAS / "grafica_integral_fraccionaria.svg",
        xs,
        series,
        "Integral fraccionaria: D^α(x²/2), α = 1, 0.5, 0, -0.5, -1",
    )
    print("-> tabla_integral_fraccionaria.csv y grafica_integral_fraccionaria.svg")


if __name__ == "__main__":
    caso_integral_fraccionaria()
