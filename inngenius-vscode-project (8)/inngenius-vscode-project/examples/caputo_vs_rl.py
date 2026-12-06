"""Caso J — Caputo vs Riemann-Liouville: dónde difieren.

Corre con:  python examples/caputo_vs_rl.py
Genera en examples/salidas/:
  - tabla_caputo_vs_rl.csv, grafica_caputo_vs_rl.svg

Fuente: lámina 'Fractional Derivative' (assets/imagenes/02-...jpg),
Sección 2: cinco definiciones (Lacroix, Liouville, Riemann-Liouville,
Cauchy y Caputo). Los casos D e I usaron una sola fórmula, que coincide
para RL y Caputo cuando f(0) = 0. Aquí, con f(x) = 1 + x²/2 y
g(x) = 1 + sin(x), f(0) = 1 y las dos definiciones difieren en
x^(-α)/Γ(1-α).

Sigue los 5 pasos de la plantilla microMathematics:
intervalo -> función -> tabla -> análisis -> gráfica.
RL diverge en x = 0 (término x^(-α)), así que la tabla y la gráfica
empiezan en x = 0.05, no en 0. Control: la integral Simpson de
Caputo D^0.5 f en [0, 2] es 1.702153730, igual que en el Caso D,
porque la constante no aporta a Caputo.
"""
import csv
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from caputo_vs_rl import (
    caputo_seno_mas_uno,
    caputo_uno_mas_x2_medio,
    diferencia_rl_caputo,
    rl_seno_mas_uno,
    rl_uno_mas_x2_medio,
    resumen_caputo_vs_rl,
)
from graficas_micromathematics import (
    analizar,
    graficar_svg,
    integral_simpson,
    intervalo,
)

SALIDAS = Path(__file__).resolve().parent / "salidas"
SALIDAS.mkdir(exist_ok=True)


def caso_caputo_vs_rl():
    r = resumen_caputo_vs_rl()
    print("=== J) Caputo vs Riemann-Liouville — f(x) = 1 + x²/2, α = 0.5 ===")
    print(f"Caputo D^0.5 f(1) = {r['caputo_f_1']:.9f} (= 1/Γ(2.5), igual que el Caso D)")
    print(f"RL     D^0.5 f(1) = {r['rl_f_1']:.9f} (= Caputo + 1/√π)")
    print(f"Diferencia en x=1 = {r['diferencia_f_1']:.9f} (= 1/√π = {r['uno_sobre_raiz_pi']:.9f})")
    print(f"Caputo D^0.5 f(2) = {r['caputo_f_2']:.9f} | RL D^0.5 f(2) = {r['rl_f_2']:.9f} "
          f"| diferencia = {r['diferencia_f_2']:.9f}")
    print(f"Con g(x) = 1 + sin(x): Caputo D^0.5 g(1) = {r['caputo_seno_1']:.9f} "
          f"| RL D^0.5 g(1) = {r['rl_seno_1']:.9f} | misma diferencia 1/√π")
    print("Controles: α = 0 da f(2) = 3 en ambas; α = 1 da f'(2) = 2 en ambas.")
    print("Límite: RL de la constante diverge en x = 0; la tabla empieza en x = 0.05.")

    # Plantilla en 5 pasos. RL diverge en 0, así que el intervalo es [0.05, 2].
    xs = intervalo(0.05, 2, 301)
    ys_cap = np.array([caputo_uno_mas_x2_medio(float(x), 0.5) for x in xs])
    ys_rl = np.array([rl_uno_mas_x2_medio(float(x), 0.5) for x in xs])
    ys_dif = np.array([diferencia_rl_caputo(float(x), 0.5) for x in xs])
    xs_cap = intervalo(0, 2, 301)
    ys_cap0 = np.array([caputo_uno_mas_x2_medio(float(x), 0.5) for x in xs_cap])
    dx = float(xs_cap[1] - xs_cap[0])
    print(f"\nIntegral Simpson de Caputo D^0.5 f en [0, 2] = "
          f"{integral_simpson(ys_cap0, dx):.9f} (exacto: 1.702153730, igual que el Caso D)")
    print("Integral analítica de RL D^0.5 f en [0, 2] = 3.297922851 "
          "(1.702153730 de Caputo + 2·√2/√π = 1.595769121 de la constante).")
    print(f"Caputo: min {analizar(xs, ys_cap)['y_min']:.4f} | max {analizar(xs, ys_cap)['y_max']:.4f} en x=2")
    print(f"RL: min {analizar(xs, ys_rl)['y_min']:.4f} | max {analizar(xs, ys_rl)['y_max']:.4f} en x=2")
    with (SALIDAS / "tabla_caputo_vs_rl.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["x", "Caputo D^0.5 f(x)", "RL D^0.5 f(x)", "RL - Caputo"])
        for x, yc, yr, yd in zip(xs, ys_cap, ys_rl, ys_dif):
            w.writerow([f"{float(x):.6f}", f"{float(yc):.6f}", f"{float(yr):.6f}", f"{float(yd):.6f}"])
    graficar_svg(
        SALIDAS / "grafica_caputo_vs_rl.svg",
        xs,
        [("Caputo D^0.5 f(x)", ys_cap), ("RL D^0.5 f(x)", ys_rl), ("RL - Caputo", ys_dif)],
        "Caputo vs Riemann-Liouville: D^0.5 (1 + x²/2) en [0.05, 2]",
    )
    print("-> tabla_caputo_vs_rl.csv y grafica_caputo_vs_rl.svg")


if __name__ == "__main__":
    caso_caputo_vs_rl()
