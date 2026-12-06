"""Ejemplo — Regresión INNGENIUS α-Fibonacci (fórmula propia).

Corre con:  python examples/regresion_inngenius.py
Genera en examples/salidas/:
  - grafica_regresion_inngenius.svg, tabla_regresion_inngenius.csv

Casos:
  E1) Datos nacidos de la propia fórmula: debe recuperar a, b, c exactos.
  E2) Curva de aprendizaje: crecimiento rápido al inicio, luego lento.
  E3) Prueba de alcance: entrena con el 70% del rango, prueba con el 30% final.
"""
import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from graficas_micromathematics import exportar_csv, graficar_svg
from regresion_inngenius import prueba_alcance, prueba_extrapolacion, regresion_inngenius

SALIDAS = Path(__file__).resolve().parent / "salidas"
SALIDAS.mkdir(exist_ok=True)


def caso_e1():
    print("=== E1) Datos de la propia fórmula: a=2, b=3, c=4, α=0.5 ===")
    xs = np.linspace(0, 10, 11)
    u = (xs - xs.min()) / (xs.max() - xs.min())
    ys = 2 + 3 * u + 4 * (u**0.5) / math.gamma(1.5)
    m = regresion_inngenius(xs, ys)
    print(f"Fórmula ajustada: {m['formula']}")
    print(f"a={m['a']:.4f} (real 2) | b={m['b']:.4f} (real 3) | c={m['c']:.4f} (real 4)")
    print(f"R² = {m['r2']:.6f} | MAE = {m['mae']:.2e} | Alcance R = {m['alcance']:.1f}")
    return xs, ys, m


def caso_e2():
    print("\n=== E2) Curva de aprendizaje: x = horas, y = puntos ===")
    xs = np.array([0, 1, 2, 3, 4, 5, 6, 8, 10], dtype=float)
    ys = np.array([5, 18, 26, 32, 37, 41, 44, 49, 53], dtype=float)
    m = regresion_inngenius(xs, ys)
    print(f"Fórmula ajustada: {m['formula']}")
    print(f"R² = {m['r2']:.4f} | MAE = {m['mae']:.3f} | RMSE = {m['rmse']:.3f}")
    lineal = np.polyfit(xs, ys, 1)
    y_lin = np.polyval(lineal, xs)
    r2_lin = 1 - np.sum((ys - y_lin) ** 2) / np.sum((ys - ys.mean()) ** 2)
    print(f"Comparación: lineal R² = {r2_lin:.4f} | INNGENIUS R² = {m['r2']:.4f}")
    for x_fut in (11, 12.5, 15):
        p = m["predecir"](x_fut)
        print(f"  x={x_fut}: ŷ={float(p['y']):.2f} (fuera de alcance {float(p['distancia_alcance'])*100:.0f}%)")
    xs_g = np.linspace(0, 15, 151)
    ys_g = np.array([float(m["predecir"](float(x))["y"]) for x in xs_g])
    exportar_csv(SALIDAS / "tabla_regresion_inngenius.csv", xs, ys, "y")
    graficar_svg(
        SALIDAS / "grafica_regresion_inngenius.svg",
        xs_g,
        [("Regresión INNGENIUS", ys_g)],
        "Regresión INNGENIUS — curva de aprendizaje",
    )
    print("-> tabla_regresion_inngenius.csv y grafica_regresion_inngenius.svg")
    return xs, ys, m


def caso_e3(xs, ys):
    print("\n=== E3) Prueba de alcance: entrena 70%, prueba 30% final ===")
    r = prueba_alcance(xs, ys)
    print(f"Corte en x={r['corte_x']:.2f} | entrena n={r['n_entrenamiento']}, prueba n={r['n_prueba']}")
    print(f"RMSE entrena {r['rmse_entrenamiento']:.3f} | RMSE prueba {r['rmse_prueba']:.3f} | R² prueba {r['r2_prueba']:.4f}")
    print(f"Cociente {r['cociente_rmse']:.2f} -> {r['veredicto']}")
    print("\nExtrapolación acotada (modelo E2):")
    m = regresion_inngenius(xs, ys)
    for e in prueba_extrapolacion(m):
        print(f"  +{e['factor']*100:.0f}%: x={e['x']:.2f}, ŷ={e['y_predicho']:.2f}, pendiente={e['pendiente_du']:.3f}")


if __name__ == "__main__":
    caso_e1()
    xs, ys, _ = caso_e2()
    caso_e3(xs, ys)
    print(f"\nListo. Salidas en: {SALIDAS}")
