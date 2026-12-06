"""Caso F — Jet supersónico Mach 3: BoTMaCHine - PIT SECTOR 9.

Corre con:  python examples/jet_mach3.py
Genera en examples/salidas/:
  - tabla_jet_mach3.csv, grafica_jet_mach3.svg

Fuente: imagen 'BoTMaCHine - MaTHGarage Architecture - PIT SECTOR 9',
en assets/imagenes/04-botmachine-mathgarage-pit-sector-9.jpg.
Datos de la imagen: Mach 3.0, fuel 78%, 3 capas, Estado OPERATIVO,
Modo DESPEGUE. Velocidad del sonido a = 343 m/s (aire a 20 °C,
valor estándar de libro, no está en la imagen).

Sigue los 5 pasos de la plantilla microMathematics:
intervalo -> función -> tabla -> análisis -> gráfica.
Control: la integral Simpson de v(t) en [0, 60] es la
distancia, 61740 m; la derivada numérica de s(t) es la
velocidad, 1029 m/s. No se proyecta con ajuste lineal/cuadrático:
s(t) es una recta por modelo (Mach 3 constante), no datos.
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
from jet_mach3 import (
    MACH,
    distancia,
    fuel_consumido,
    fuel_restante,
    ms_a_kmh,
    resumen_jet,
    tiempo_a_distancia,
    velocidad,
    velocidad_jet,
)

SALIDAS = Path(__file__).resolve().parent / "salidas"
SALIDAS.mkdir(exist_ok=True)


def caso_jet_mach3():
    r = resumen_jet()
    v = r["v_ms"]
    print("=== F) Jet supersónico Mach 3 — BoTMaCHine, PIT SECTOR 9 ===")
    print("Modelo: crucero a Mach 3 constante (la imagen da la velocidad, no la curva de despegue).")
    print(f"v = Mach {MACH} x 343 m/s = {v:.1f} m/s = {r['v_kmh']:.1f} km/h")
    print(f"  (a 15 °C, a = 340.3 m/s: v = {r['v_15c_ms']:.1f} m/s = {r['v_15c_kmh']:.2f} km/h)")
    print(f"Distancia en 60 s: s = 1029 x 60 = {r['s_60s_m']:.0f} m = {r['s_60s_km']:.2f} km")
    print(f"En 10 s: {r['s_10s_m']:.0f} m; en 30 s: {r['s_30s_m']:.0f} m")
    print(f"Tiempo para 1 km: {r['t_1km_s']:.6f} s; 10 km: {r['t_10km_s']:.6f} s; 100 km: {r['t_100km_s']:.6f} s")
    print(f"Veces el NEON GT (27.777778 m/s): {r['veces_neon_gt']:.3f} veces más rápido")
    print(f"Fuel: restante {fuel_restante():.0f}%, consumido {fuel_consumido():.0f}% (de 100)")
    print("Capas: 1 MaTHGarage Engineer -> 2 MonKI.NnGeNiUs, La Voz -> 3 PIT SECTOR 9, Acción")
    print("Límite: sin tasa de consumo en la imagen no hay autonomía ni distancia máxima con el 78%.")

    # Plantilla en 5 pasos, en [0, 60] s.
    xs = intervalo(0, 60, 601)
    vs = np.array([velocidad(float(t), v) for t in xs])
    ss_km = np.array([distancia(float(t), v) / 1000.0 for t in xs])
    dx = float(xs[1] - xs[0])
    print(f"\nIntegral Simpson de v(t) en [0, 60] = {integral_simpson(vs, dx):.6f} m (exacto: 61740)")
    print(f"Derivada numérica de s(t) en t=30 = {derivada_numerica(lambda t: distancia(t, v), 30.0):.6f} m/s (exacto: v)")
    print(f"s(t): min {analizar(xs, ss_km)['y_min']:.2f} | max {analizar(xs, ss_km)['y_max']:.2f} km en t=60")
    with (SALIDAS / "tabla_jet_mach3.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["t (s)", "v (m/s)", "v (km/h)", "s (m)", "s (km)"])
        for t, vv in zip(xs, vs):
            s = distancia(float(t), v)
            w.writerow([f"{float(t):.6f}", f"{float(vv):.6f}", f"{ms_a_kmh(float(vv)):.6f}", f"{float(s):.6f}", f"{float(s)/1000.0:.6f}"])
    graficar_svg(
        SALIDAS / "grafica_jet_mach3.svg",
        xs,
        [("s(t) en km", ss_km)],
        "Jet Mach 3: s(t) = 1029*t, 0-60 s (61.74 km)",
    )
    print("-> tabla_jet_mach3.csv y grafica_jet_mach3.svg")


if __name__ == "__main__":
    caso_jet_mach3()
