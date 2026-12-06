"""Caso M — microMathematics INNGENIUS, la versión completa.

Corre con:  python examples/micromathematics_inngenius.py
Genera en examples/salidas/:
  - tabla_funcion_micro.csv, grafica_funcion_micro.svg (§2)
  - tabla_caracol.csv, grafica_caracol.svg (§3.1, polar)
  - tabla_arce.csv, grafica_arce.svg (§3.2, polar)
  - tabla_icono.csv, grafica_icono.svg (§6.2, icono de la app)
  - tabla_binomio.csv, grafica_binomio.svg (§5.2)
  - mapa_3d.svg (§4, mapa de calor de F(x, y))

Fuente: microMathematics Plus v2.23.3, manual en español,
``docs/microMathematics-v2.23.3-es.pdf``. Cada sección corre con
la plantilla de 5 pasos: intervalo -> función -> tabla -> análisis
-> gráfica. El ruido del arce japonés usa semilla fija (7) para
que la salida sea reproducible.
"""
import csv
import math
import random
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from graficas_micromathematics import (
    analizar,
    exportar_csv,
    graficar_svg,
    intervalo,
)
from micromathematics_inngenius import (
    Hoja,
    arce_s1,
    arce_s2,
    binomio_exacta,
    curva_polar,
    f_grafica,
    funcion_3d_f,
    g_grafica,
    graficar_mapa_calor_svg,
    h_grafica,
    integral_manual_exacta,
    integral_manual_simpson,
    matriz_manual_m,
    matriz_r_manual,
    punto_icono,
    r_arce,
    r_caracol,
    r_icono,
    resumen_caso_m,
    serie_binomio,
    superficie_matrices,
)

SALIDAS = Path(__file__).resolve().parent / "salidas"
SALIDAS.mkdir(exist_ok=True)


def seccion_1_hoja():
    print("=== §1) Hoja: constantes, unidades, matriz, vista ===")
    hoja = Hoja()
    hoja.definir_constante("N", 300)
    hoja.definir_constante("pi", math.pi)
    hoja.definir_constante("v", 10, "km/hr")
    print(f"N = {hoja.valor('N')} | v = 10 km/hr = {hoja.valor('v').a('m/s').valor:.4f} m/s")
    print(f"z = 5 + 3i, |z| = {abs(5 + 3j):.9f}")
    r = matriz_r_manual()
    print(f"Matriz r: {r.vector()} (r1 sin asignar = 0)")
    m = matriz_manual_m()
    print(f"M(5, 10) = {m[5, 10]:.5f} | M(10, 5) = {m[10, 5]:.5f} | M(10i, 100) = {m[10j, 100]}")
    hoja.definir_intervalo("x", 0, 10, 101)
    hoja.definir_funcion("f", lambda x: x**2)
    vista = hoja.calcular("f", "x")
    print(f"Vista f(x)=x² en [0,10]: primeros {vista['primeros']} ... último {vista['ultimo']}")


def seccion_2_grafica():
    print("\n=== §2) Gráfica de una función en [-30, 30] ===")
    xs = intervalo(-30, 30, 301)
    ys_f = np.array([f_grafica(float(x)) for x in xs])
    ys_g = np.array([g_grafica(float(x)) for x in xs])
    ys_h = np.array([h_grafica(float(x)) for x in xs])
    for nombre, ys in (("f", ys_f), ("g", ys_g), ("h", ys_h)):
        a = analizar(xs, ys)
        print(f"{nombre}: min {a['y_min']:.3f} | max {a['y_max']:.3f} | media {a['media']:.3f}")
    print(f"f(0) = {f_grafica(0):.1f} | g(0) = {g_grafica(0):.1f} | h(0) = {h_grafica(0):.1f}")
    with (SALIDAS / "tabla_funcion_micro.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["x", "f(x)", "g(x)", "h(x)"])
        for x, yf, yg, yh in zip(xs, ys_f, ys_g, ys_h):
            w.writerow([f"{float(x):.6f}", f"{float(yf):.6f}", f"{float(yg):.6f}", f"{float(yh):.6f}"])
    graficar_svg(
        SALIDAS / "grafica_funcion_micro.svg",
        xs,
        [("f(x) = 25 + 10*sin(sqrt|x|)", ys_f), ("g(x) = e^|x|/15", ys_g), ("h(x) = min(f, g)", ys_h)],
        "f, g y h en [-30, 30] (microMathematics §2)",
    )
    print("-> tabla_funcion_micro.csv y grafica_funcion_micro.svg")


def seccion_3_polar():
    print("\n=== §3) Polar: caracol y arce japonés ===")
    fs = intervalo(0.01, 300, 601)
    xs_c, ys_c = curva_polar(fs, r_caracol)
    print(f"Caracol: r1(0) = 1.1 | r(1) = {r_caracol(1):.6f} | r(10) = {r_caracol(10):.6f}")
    print(f"  x en f=0: {xs_c[0]:.3f} | y máx: {float(np.max(ys_c)):.3f}")
    exportar_csv(SALIDAS / "tabla_caracol.csv", xs_c, ys_c, "y")
    graficar_svg(SALIDAS / "grafica_caracol.svg", xs_c, [("caracol", ys_c)], "Caracol polar (§3.1)")
    rng = random.Random(7)
    ruidos = [rng.random() * 2 - 1 for _ in fs]
    fs_a = intervalo(0.01, 100, 501)
    rng_a = random.Random(7)
    ruidos_a = [rng_a.random() * 2 - 1 for _ in fs_a]
    # El ruido es random(2) − 1 con semilla fija; se pasa por valor,
    # no dentro de la función, para que la salida sea reproducible.
    rs_a = np.array([r_arce(float(f), float(n)) for f, n in zip(fs_a, ruidos_a)])
    xs_a = rs_a * np.cos(fs_a)
    ys_a = rs_a * np.sin(fs_a)
    print(f"Arce: s1(0) = {arce_s1(0):.1f} | s2(0) = {arce_s2(0):.2f} | r(1, ruido 0) = {r_arce(1):.6f}")
    print(f"  Ruido con semilla 7: primer valor {ruidos[0]:.4f} (en [-1, 1))")
    exportar_csv(SALIDAS / "tabla_arce.csv", xs_a, ys_a, "y")
    graficar_svg(SALIDAS / "grafica_arce.svg", xs_a, [("arce japonés", ys_a)], "Arce japonés polar (§3.2)")
    print("-> tabla_caracol.csv, grafica_caracol.svg, tabla_arce.csv y grafica_arce.svg")


def seccion_4_3d():
    print("\n=== §4) Gráfico 3D ===")
    print(f"F(0, 0) = {funcion_3d_f(0, 0):.1f} | F(1, 0) = {funcion_3d_f(1, 0):.6f} (= sin 3)")
    sup = superficie_matrices(100, 100)
    print(f"Superficie por matrices: F(50, 50) = {float(sup['F'][50, 50]):.1f} (centro, exacto)")
    print(f"  F: min {float(sup['F'].min()):.3f} | max {float(sup['F'].max()):.3f}")
    xs = np.linspace(-2, 2, 41)
    ys = np.linspace(-3, 3, 41)
    z = np.array([[funcion_3d_f(float(x), float(y)) for y in ys] for x in xs])
    graficar_mapa_calor_svg(
        SALIDAS / "mapa_3d.svg", xs, ys, z, "F(x, y) = sin(3x²)·cos(y²) (§4)"
    )
    print("-> mapa_3d.svg")


def seccion_5_series_e_integral():
    print("\n=== §5) Series e integrales ===")
    print(f"Binomio (1+0.25)^0.5: exacto {binomio_exacta(0.25, 0.5):.9f} | "
          f"serie N=10: {serie_binomio(0.25, 0.5, 10):.9f}")
    print(f"Binomio (1+3)²: serie N=2 = {serie_binomio(3, 2, 2):.1f} (exacto)")
    # Gráfica del binomio en [0, 1]: la serie solo es buena cerca de 0.
    xb = intervalo(0, 1, 101)
    yb = np.array([binomio_exacta(float(x), 0.5) for x in xb])
    yb_s = np.array([serie_binomio(float(x), 0.5, 10) for x in xb])
    exportar_csv(SALIDAS / "tabla_binomio.csv", xb, yb, "(1+x)^0.5")
    graficar_svg(
        SALIDAS / "grafica_binomio.svg",
        xb,
        [("(1+x)^0.5", yb), ("serie N=10", yb_s)],
        "(1+x)^0.5 vs serie de binomios (§5.2)",
    )
    print(f"Integral §5.3: Simpson = {integral_manual_simpson():.9f} | "
          f"exacta 9·√3/2 = {integral_manual_exacta():.9f} | "
          f"error = {abs(integral_manual_simpson() - integral_manual_exacta()):.2e}")
    print("-> tabla_binomio.csv y grafica_binomio.svg")


def seccion_6_icono():
    print("\n=== §6.2) Icono de la app ===")
    fs = intervalo(0.01, 150, 601)
    xs = np.array([punto_icono(float(f))[0] for f in fs])
    ys = np.array([punto_icono(float(f))[1] for f in fs])
    print(f"s(0) = 4 | r(0) = {r_icono(0):.1f} | punto en f=0: {punto_icono(0)}")
    print(f"r(1) = {r_icono(1):.6f} | r máx en [0, 150]: {float(np.max(np.sqrt(xs**2 + ys**2))):.3f}")
    exportar_csv(SALIDAS / "tabla_icono.csv", xs, ys, "y")
    graficar_svg(SALIDAS / "grafica_icono.svg", xs, [("icono", ys)], "Icono microMathematics (§6.2)")
    print("-> tabla_icono.csv y grafica_icono.svg")


if __name__ == "__main__":
    seccion_1_hoja()
    seccion_2_grafica()
    seccion_3_polar()
    seccion_4_3d()
    seccion_5_series_e_integral()
    seccion_6_icono()
    r = resumen_caso_m()
    print(f"\nResumen Caso M: integral Simpson {r['integral_simpson']:.9f} "
          f"(exacta {r['integral_exacta']:.9f}), "
          f"Taylor cos(1) N=5 = {r['taylor_cos_1_5']:.9f} "
          f"(error {r['taylor_cos_error_1_5']:.2e})")
    print(f"Listo. Salidas en: {SALIDAS}")
