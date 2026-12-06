"""Caso L — Tabla histórica corregida y seno fraccionario con leyenda correcta.

Corre con:  python examples/tabla_historica_corregida.py
Genera en examples/salidas/:
  - tabla_seno_corregido.csv, grafica_seno_corregido.svg

Fuente: lámina 'Fractional Derivative' (assets/imagenes/02-...jpg),
con la descripción que Christian pasó el 2026-12-06. Lo que faltaba
corregir, después de los casos D, I y J:
  - "Laprôix" -> Lacroix (1819); "Léonville" -> Liouville (1832).
  - Cauchy: faltaba el signo ∫ y el denominador Γ(-α) no corresponde
    a una integral de orden ν > 0.
  - Laurent (1884): símbolos faltantes; la fórmula completa es la de
    Cauchy en el plano complejo.
  - Seno: la gráfica derecha tiene las etiquetas invertidas. En x = 0
    la curva que vale 1 es α = 1 (cos) y la que vale 0 es α = 0 (sin).
  - Fase sin(x + απ/2): en x = 0, α = 0.5 da 0.707106781, mientras
    que la RL con límite 0 da 0.

Sigue los 5 pasos de la plantilla microMathematics:
intervalo -> función -> tabla -> análisis -> gráfica.
Control: la integral Simpson de D^0.5 sin(x) en [0, 2] es 1.299950344,
que es D^-0.5 sin(2) del Caso I. Límite: la integral de Cauchy por
Simpson directo solo se verifica con ν = 1 y ν = 2, porque con
ν = 0.5 el núcleo (x-t)^-0.5 diverge en t = x.
"""
import csv
import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from graficas_micromathematics import (
    analizar,
    graficar_svg,
    integral_simpson,
    intervalo,
)
from tabla_historica_corregida import (
    TABLA_CORREGIDA,
    cauchy_integral_simpson,
    cauchy_integral_x2_medio,
    lacroix_potencia,
    liouville_exponencial,
    liouville_potencia_negativa,
    resumen_tabla_corregida,
    seno_fase,
    seno_rl,
)

SALIDAS = Path(__file__).resolve().parent / "salidas"
SALIDAS.mkdir(exist_ok=True)


def caso_tabla_corregida():
    r = resumen_tabla_corregida()
    print("=== L) Tabla histórica corregida — lámina de LiNeΔX ===")
    for d in TABLA_CORREGIDA:
        print(f"- {d['autor']} ({d['anio']}): {d['error_en_lamina']} {d['estado']}")
    print(f"\nLacroix D^0.5 x(1) = {r['lacroix_d_medio_x_1']:.9f} (= 2/sqrt(pi)) "
          f"| D^0.5 x(4) = {r['lacroix_d_medio_x_4']:.9f}")
    print(f"Lacroix D^0.5 (x^2/2) en x=1 = {r['lacroix_d_medio_f_1']:.9f} (Caso D)")
    print(f"Liouville D^0.5 e^x en x=1 = {r['liouville_exp_1_1']:.9f} (= e) "
          f"| D^0.5 e^(2x) en x=1 = {r['liouville_exp_2_1']:.9f} (= sqrt(2)*e^2)")
    print(f"Liouville D^1 x^-2 en x=1 = {r['liouville_neg_nu1_1'].real:.9f} "
          f"| D^2 x^-2 = {r['liouville_neg_nu2_1'].real:.9f}")
    print(f"Liouville D^0.5 x^-2 en x=1 = {r['liouville_neg_nu_medio_1']} "
          "(imaginario puro, sin curva real)")
    print(f"Cauchy I^1 (x^2/2) en x=2 = {r['cauchy_i1_f_2']:.9f} (= 4/3) "
          f"| I^2 = {r['cauchy_i2_f_2']:.9f} (= 2/3) "
          f"| I^0.5 = {r['cauchy_i_medio_f_2']:.9f}")
    print(f"Cauchy por Simpson: I^1 = {cauchy_integral_simpson(2.0, 1.0):.9f} "
          f"| I^2 = {cauchy_integral_simpson(2.0, 2.0):.9f} (coinciden con lo analítico)")
    print(f"\nSeno en x=0: alpha=0 -> {r['seno_rl_0_a0']:.9f} | "
          f"alpha=0.5 -> {r['seno_rl_0_a_medio']:.9f} | "
          f"alpha=1 -> {r['seno_rl_0_a1']:.9f} (la curva que vale 1 es alpha=1)")
    print(f"Seno en x=pi/2: alpha=0.5 -> {r['seno_rl_pi_medio_a_medio']:.9f}")
    print(f"Fase en x=0, alpha=0.5 = {r['fase_0_a_medio']:.9f} "
          f"| RL = 0 | diferencia = {r['diferencia_fase_rl_0_a_medio']:.9f}")

    # Plantilla en 5 pasos, en [0, 10] como la gráfica derecha de la lámina.
    xs = intervalo(0, 10, 501)
    series = []
    for alpha in (0.0, 0.5, 1.0):
        ys = np.array([seno_rl(float(x), alpha) for x in xs])
        series.append((f"alpha = {alpha:g}", ys))
    xs2 = intervalo(0, 2, 501)
    ys2 = np.array([seno_rl(float(x), 0.5) for x in xs2])
    dx2 = float(xs2[1] - xs2[0])
    print(f"\nIntegral Simpson de D^0.5 sin en [0, 2] = "
          f"{integral_simpson(ys2, dx2):.9f} (exacto: D^-0.5 sin(2) = 1.299950344)")
    print(f"D^0.5 sin: min {analizar(xs, series[1][1])['y_min']:.4f} "
          f"| max {analizar(xs, series[1][1])['y_max']:.4f}")
    with (SALIDAS / "tabla_seno_corregido.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["x", "D^0 sin(x) = sin(x)", "D^0.5 sin(x)", "D^1 sin(x) = cos(x)"])
        for i, x in enumerate(xs):
            w.writerow([f"{float(x):.6f}"] + [f"{float(s[1][i]):.6f}" for s in series])
    graficar_svg(
        SALIDAS / "grafica_seno_corregido.svg",
        xs,
        series,
        "D^alpha sin(x) en [0, 10], leyenda corregida",
    )
    print("-> tabla_seno_corregido.csv y grafica_seno_corregido.svg")


if __name__ == "__main__":
    caso_tabla_corregida()
