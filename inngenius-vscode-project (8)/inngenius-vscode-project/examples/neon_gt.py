"""Caso E — NEON GT CONCEPT: 0-100 km/h en 1.8 s.

Corre con:  python examples/neon_gt.py
Genera en examples/salidas/:
  - tabla_neon_gt.csv, grafica_neon_gt.svg

Fuente: imagen 'NEON GT CONCEPT — Hyper Future', en
assets/imagenes/03-neon-gt-concept.jpg. Datos de la imagen:
~1200 HP, 0-100 km/h en 1.8 s, 4620 x 2100 x 1080 mm.

Sigue los 5 pasos de la plantilla microMathematics:
intervalo -> función -> tabla -> análisis -> gráfica.
Control: la integral Simpson de v(t) en [0, 1.8] es la
distancia, 25.0 m exactos; la derivada numérica de v(t)
es la aceleración, 15.432099 m/s^2.
No se proyecta con ajuste lineal/cuadrático: v(t) es
una recta por modelo (aceleración constante), no datos.
"""
import csv
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from graficas_micromathematics import (
    analizar,
    derivada_numerica,
    graficar_svg,
    integral_simpson,
    intervalo,
)
from neon_gt import (
    G,
    T_0_100,
    V_FINAL_KMH,
    aceleracion_neon,
    distancia,
    hp_a_kw,
    huella_m2,
    kmh_a_ms,
    ms_a_kmh,
    resumen_neon,
    tiempo_a_velocidad,
    velocidad,
)

SALIDAS = Path(__file__).resolve().parent / "salidas"
SALIDAS.mkdir(exist_ok=True)


def caso_neon_gt():
    r = resumen_neon()
    a = r["a_ms2"]
    print("=== E) NEON GT CONCEPT: 0-100 km/h en 1.8 s ===")
    print("Modelo: aceleración constante (la media entre 0 y 100 km/h).")
    print(f"v_final = 100 km/h = {r['v_final_ms']:.6f} m/s")
    print(f"a = 27.777778 / 1.8 = {a:.6f} m/s^2 = {r['a_g']:.4f} g (g = {G} m/s^2)")
    print(f"Distancia 0-100: s = (1/2)*a*t^2 = {r['distancia_0_100_m']:.4f} m")
    print(f"En t=1 s: v = {r['v_1s_kmh']:.2f} km/h, s = {r['s_1s_m']:.4f} m")
    print(f"Tiempo a 60 km/h: {r['t_60_kmh_s']:.2f} s; a 50 km/h: {tiempo_a_velocidad(50.0, a):.2f} s")
    print(f"Potencia ~1200 HP = {r['potencia_kw_metrica']:.2f} kW (HP métrico)")
    print(f"  (con HP imperial serían {r['potencia_kw_imperial']:.2f} kW; la imagen dice '~1200 HP')")
    print(f"Huella: 4.62 x 2.10 m = {r['huella_m2']:.3f} m^2; largo/ancho = {r['largo_ancho']:.2f}")
    print("Límite: sin la masa en la imagen no hay fuerza ni energía cinética.")

    # Plantilla en 5 pasos, en [0, 1.8] s.
    xs = intervalo(0, T_0_100, 181)
    vs = np.array([velocidad(float(t), a) for t in xs])
    ss = np.array([distancia(float(t), a) for t in xs])
    dx = float(xs[1] - xs[0])
    print(f"\nIntegral Simpson de v(t) en [0, 1.8] = {integral_simpson(vs, dx):.6f} m (exacto: 25.0)")
    print(f"Derivada numérica de v(t) en t=1 = {derivada_numerica(lambda t: velocidad(t, a), 1.0):.6f} m/s^2 (exacto: a)")
    print(f"v(t): min {analizar(xs, vs)['y_min']:.2f} | max {analizar(xs, vs)['y_max']:.2f} m/s en t=1.8")
    with (SALIDAS / "tabla_neon_gt.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["t (s)", "v (m/s)", "v (km/h)", "s (m)"])
        for t, v, s in zip(xs, vs, ss):
            w.writerow([f"{float(t):.6f}", f"{float(v):.6f}", f"{ms_a_kmh(float(v)):.6f}", f"{float(s):.6f}"])
    graficar_svg(
        SALIDAS / "grafica_neon_gt.svg",
        xs,
        [("v(t) en m/s", vs), ("s(t) en m", ss)],
        "NEON GT: v(t) y s(t), 0-100 km/h en 1.8 s (a constante)",
    )
    print("-> tabla_neon_gt.csv y grafica_neon_gt.svg")


if __name__ == "__main__":
    caso_neon_gt()
