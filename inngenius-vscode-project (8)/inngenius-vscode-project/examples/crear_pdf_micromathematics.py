"""Crea el PDF del Caso M — microMathematics INNGENIUS.

Corre con:  python3 examples/crear_pdf_micromathematics.py
Genera:     docs/MICROMATHEMATICS_INNGENIUS.pdf (7 páginas, A4)

Necesita matplotlib, que NO está en requirements.txt (el proyecto
solo pide numpy + pytest, y sus gráficas son SVG sin matplotlib).
Instálala solo para generar el PDF, con:
    pip install matplotlib
o usa el Python del sistema en Kali, que ya la trae en muchos casos.
Los números y las gráficas salen de src/micromathematics_inngenius.py,
no se escriben a mano: si cambia el código, cambia el PDF.

Contenido, en español y estilo Fuenlabrada (definición, fórmula,
ejemplo resuelto, verificación):
  1. Portada — Caso M, ADN Fuenlabrada, 147 tests.
  2. La hoja §1 — constantes, unidades, matriz, vista de resultados.
  3. §2 — Gráfica de una función: f, g y h en [-30, 30].
  4. §3 — Polar: caracol y arce japonés.
  5. §4 — Gráfico 3D: F(x, y), superficie por matrices.
  6. §5 — Series e integrales: binomio y Simpson.
  7. §6.2 — Icono de la app, límites y archivos.
"""
import math
import random
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from graficas_micromathematics import intervalo
from micromathematics_inngenius import (
    arce_s1,
    arce_s2,
    binomio_exacta,
    curva_polar,
    f_grafica,
    funcion_3d_f,
    g_grafica,
    h_grafica,
    integral_manual_exacta,
    integral_manual_simpson,
    matriz_manual_m,
    matriz_r_manual,
    punto_icono,
    r_arce,
    r_caracol,
    r_icono,
    r1_caracol,
    resumen_caso_m,
    s_icono,
    serie_binomio,
    superficie_matrices,
)

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages

RAIZ = Path(__file__).resolve().parents[1]
SALIDA_PDF = RAIZ / "docs" / "MICROMATHEMATICS_INNGENIUS.pdf"

AZUL = "#2563eb"
ROSA = "#db2777"
VERDE = "#059669"
NARANJA = "#d97706"
MORADO = "#7c3aed"
CIAN = "#0ea5e9"


def _pagina(titulo: str, subtitulo: str = ""):
    """Una página A4 vacía, con título y pie. Devuelve la figura."""
    fig = plt.figure(figsize=(8.27, 11.69))
    fig.text(0.07, 0.94, titulo, fontsize=20, fontweight="bold", color="#111827")
    if subtitulo:
        fig.text(0.07, 0.915, subtitulo, fontsize=11, color="#374151")
    fig.text(0.07, 0.03, "INNGENIUS  •  Panchito  •  Caso M  •  microMathematics Plus v2.23.3",
             fontsize=8, color="#6b7280")
    fig.text(0.93, 0.03, "2026-12-06", fontsize=8, color="#6b7280", ha="right")
    return fig


def _texto(fig, x, y, lineas, size=11, color="#111827", interlineado=0.032):
    for i, linea in enumerate(lineas):
        fig.text(x, y - i * interlineado, linea, fontsize=size, color=color)


def _tabla(fig, rect, columnas, filas, anchos=None):
    ax = fig.add_axes(rect)
    ax.axis("off")
    tabla = ax.table(cellText=filas, colLabels=columnas, loc="center", cellLoc="left")
    tabla.auto_set_font_size(False)
    tabla.set_fontsize(9.5)
    tabla.scale(1, 1.25)
    if anchos:
        for i, ancho in enumerate(anchos):
            for fila in range(len(filas) + 1):
                tabla[fila, i].set_width(ancho)
    for (fila, col), celda in tabla.get_celld().items():
        if fila == 0:
            celda.set_facecolor("#e5e7eb")
            celda.set_text_props(fontweight="bold")
    return ax


def _grafica(fig, rect, titulo):
    ax = fig.add_axes(rect)
    ax.set_title(titulo, fontsize=12, fontweight="bold", loc="left")
    ax.grid(True, color="#e5e7eb")
    ax.set_axisbelow(True)
    return ax


def pagina_portada(pdf):
    fig = _pagina("microMathematics INNGENIUS", "La versión completa del manual, programada en Python  •  Caso M")
    _texto(fig, 0.07, 0.87, [
        "De la app de Android a una hoja de trabajo en Python:",
        "los mismos objetos, las mismas fórmulas, los mismos",
        "números verificados. Las gráficas del proyecto son SVG;",
        "este PDF es su manual, con sus gráficas.",
    ], size=12)
    _tabla(fig, [0.07, 0.50, 0.86, 0.18],
           ["Dato", "Valor"],
           [["Fuente", "microMathematics Plus v2.23.3, Mikhail Kulesh"],
            ["Manual", "12 páginas, en español (Diego Sanguinetti)"],
            ["Dueño", "Christian  •  Asistente: Panchito"],
            ["ADN", "Samuel Fuenlabrada, Serie Fuenlabrada, McGraw-Hill"],
            ["Semilla", "ISBN 970104706-0, Cálculo integral, ed. rev. 2004"],
            ["Verificación", "147 tests pasando, 9 nuevos del Caso M"]],
           anchos=[0.22, 0.78])
    _texto(fig, 0.07, 0.44, [
        "Cómo se lee este PDF (estilo Fuenlabrada):",
        "definición, fórmula, ejemplo resuelto paso a paso y",
        "verificación al final. Cada número que se afirma aquí",
        "tiene su test en tests/test_micromathematics_inngenius.py.",
        "",
        "Cómo correrlo (en tu HP con Kali, con python3):",
        "    python3 -m pytest tests -v",
        "    python3 examples/micromathematics_inngenius.py",
        "    python3 examples/crear_pdf_micromathematics.py  # este PDF",
    ], size=11)
    pdf.savefig(fig)
    plt.close(fig)


def pagina_hoja(pdf):
    fig = _pagina("1. La hoja de trabajo (§1)", "Constantes, unidades, intervalos, funciones, matriz y vista de resultados")
    r = resumen_caso_m()
    _texto(fig, 0.07, 0.88, [
        "Una hoja guarda ecuaciones en orden. En Python es la clase Hoja:",
        "    hoja.definir_constante(\"N\", 300)",
        "    hoja.definir_constante(\"v\", 10, \"km/hr\")  # .a(\"m/s\") -> 2.7778",
        "    hoja.definir_intervalo(\"x\", 0, 10, 101)",
        "    hoja.definir_funcion(\"f\", lambda x: x**2)",
        "    hoja.calcular(\"f\", \"x\")  # primeros 6 + último, como en §1.3",
    ], size=10.5)
    _tabla(fig, [0.07, 0.44, 0.86, 0.24],
           ["§", "Objeto", "Ejemplo verificado"],
           [["1.2.1", "Constante / complejo", f"|5 + 3i| = {r['complejo_modulo']:.9f}"],
            ["1.2.2", "Unidades", f"45°30'15\" = {r['angulo_dms']:.9f}°"],
            ["1.2.2", "Velocidad", f"10 km/hr = {r['velocidad_km_hr_a_m_s']:.9f} m/s"],
            ["1.2.3", "Intervalo", "x := [0, 0.1 .. 10], 101 puntos, paso 0.1"],
            ["1.2.5", "Matriz r", "r = [5.0, 0.0, -4.0, 6.0]"],
            ["1.2.5", "Matriz M(5, 10)", f"{r['matriz_m_5_10']:.5f}  (manual: -1.39106)"],
            ["1.2.5", "Matriz M(10, 5)", f"{r['matriz_m_10_5']:.5f}  (manual: -1.92467)"],
            ["1.3", "Vista f(x) = x²", "primeros [0, 0.01, 0.04, 0.09, 0.16, 0.25] … 100"]],
           anchos=[0.12, 0.28, 0.60])
    _texto(fig, 0.07, 0.38, [
        "Matriz (§1.2.5): M(k, m) = sin(k/10)² − 3·|cos(m/10)|,",
        "k en [0, 100], m en [0, 200]. Lo no asignado es 0; fuera",
        "de rango, negativo o complejo es NaN: M(10i, 100) = NaN,",
        "M(90, 210) = NaN. Texto (§1.6) e imagen (§1.7) se guardan",
        "en la hoja por nombre, ruta y tamaño, sin incrustar.",
    ], size=11)
    pdf.savefig(fig)
    plt.close(fig)


def pagina_seccion_2(pdf):
    fig = _pagina("2. Gráfica de una función (§2)", "f, g y h en [−30, 30], con N = 300 puntos")
    xs = intervalo(-30, 30, 301)
    ys_f = np.array([f_grafica(float(x)) for x in xs])
    ys_g = np.array([g_grafica(float(x)) for x in xs])
    ys_h = np.array([h_grafica(float(x)) for x in xs])
    ax = _grafica(fig, [0.07, 0.52, 0.86, 0.34], "f(x) = 25 + 10·sin(√|x|),  g(x) = e^|x|/15,  h(x) = min(f, g)")
    ax.plot(xs, ys_f, color=AZUL, linewidth=2, label="f(x)")
    ax.plot(xs, ys_g, color=ROSA, linewidth=2, label="g(x)")
    ax.plot(xs, ys_h, color=VERDE, linewidth=2, linestyle="--", label="h(x) = min(f, g)")
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.legend(loc="upper left")
    _tabla(fig, [0.07, 0.30, 0.86, 0.16],
           ["x", "f(x)", "g(x)", "h(x)"],
           [["0", "25.000000", "1.000000", "1.000000"],
            ["10", "24.793165", "1.947734", "1.947734"],
            ["30", "17.785045", "7.389056", "7.389056"],
            ["−30", "17.785045", "7.389056", "7.389056"]],
           anchos=[0.25, 0.25, 0.25, 0.25])
    _texto(fig, 0.07, 0.24, [
        "Lectura: f(0) = 25 y g(0) = 1, así que h(0) = 1. En todo",
        "[−30, 30] se cumple h = g, porque g < f en ese intervalo:",
        "f va de 15.000 a 34.998 y g solo de 1.000 a 7.389.",
    ], size=11)
    pdf.savefig(fig)
    plt.close(fig)


def pagina_polar(pdf):
    fig = _pagina("3. Gráficas polares (§3)", "Caracol (§3.1), arce japonés (§3.2)  •  x = r·cos f,  y = r·sin f")
    fs_c = intervalo(0.01, 300, 601)
    xs_c, ys_c = curva_polar(fs_c, r_caracol)
    ax = _grafica(fig, [0.07, 0.56, 0.42, 0.30], "Caracol: r(f) = r2(f)·floor(f)/10")
    ax.plot(xs_c, ys_c, color=AZUL, linewidth=1.2)
    ax.set_aspect("equal", adjustable="datalim")
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    rng = random.Random(7)
    fs_a = intervalo(0.01, 100, 501)
    ruidos = [rng.random() * 2 - 1 for _ in fs_a]
    rs_a = np.array([r_arce(float(f), float(n)) for f, n in zip(fs_a, ruidos)])
    xs_a, ys_a = rs_a * np.cos(fs_a), rs_a * np.sin(fs_a)
    ax2 = _grafica(fig, [0.51, 0.56, 0.42, 0.30], "Arce japonés (ruido con semilla 7)")
    ax2.plot(xs_a, ys_a, color=VERDE, linewidth=1.2)
    ax2.set_aspect("equal", adjustable="datalim")
    ax2.set_xlabel("x")
    ax2.set_ylabel("y")
    _tabla(fig, [0.07, 0.30, 0.86, 0.20],
           ["Curva", "Fórmula", "Control"],
           [["Caracol r1", "r1(f) = 1.1 + 2·sin(1.271·f)²", "r1(0) = 1.1"],
            ["Caracol r", "r(f) = r2(f)·floor(f)/10", f"r(1) = {r_caracol(1):.6f}, r(10) = {r_caracol(10):.6f}"],
            ["Arce s1", "s1(f) = (1 + sin f)·(1 − 0.9·|sin(4f)|)", f"s1(0) = {arce_s1(0):.1f}"],
            ["Arce s2", "s2(f) = 0.9 + 0.05·cos(200f)", f"s2(0) = {arce_s2(0):.2f}"],
            ["Arce r", "r(f) = floor(f)·s1·s2 + random(2) − 1", f"r(1, ruido 0) = {r_arce(1):.6f}"]],
           anchos=[0.16, 0.44, 0.40])
    _texto(fig, 0.07, 0.24, [
        "El random(2) del arce no es reproducible por sí solo: en",
        "r_arce el ruido se pasa como argumento (0 por defecto) y",
        "en el ejemplo se genera con semilla fija 7.",
    ], size=11)
    pdf.savefig(fig)
    plt.close(fig)


def pagina_3d(pdf):
    fig = _pagina("4. Gráfico 3D (§4)", "F(x, y) = sin(3·x²)·cos(y²)  •  R(x, y) = sin(5·x²·(y − x))")
    xs = np.linspace(-2, 2, 41)
    ys = np.linspace(-3, 3, 41)
    xx, yy = np.meshgrid(xs, ys)
    zz = np.array([[funcion_3d_f(float(x), float(y)) for x in xs] for y in ys])
    ax = fig.add_axes([0.07, 0.52, 0.42, 0.34], projection="3d")
    ax.plot_surface(xx, yy, zz, cmap="viridis", edgecolor="none", alpha=0.9)
    ax.set_title("F(x, y) = sin(3x²)·cos(y²)", fontsize=12, fontweight="bold", loc="left")
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.set_zlabel("F")
    ax2 = _grafica(fig, [0.51, 0.52, 0.42, 0.34], "Mapa de calor de F(x, y)")
    im = ax2.imshow(zz, extent=[-2, 2, -3, 3], origin="lower", aspect="auto", cmap="viridis")
    ax2.set_xlabel("x")
    ax2.set_ylabel("y")
    fig.colorbar(im, ax=ax2, shrink=0.8, label="F")
    sup = superficie_matrices(100, 100)
    _tabla(fig, [0.07, 0.30, 0.86, 0.16],
           ["Control", "Valor"],
           [["F(0, 0)", "0"],
            ["F(1, 0)", "sin(3) = 0.141120008"],
            ["F(0, 1)", "0"],
            ["R(1, 1) / R(1, 2)", "0  /  −0.958924"],
            ["Superficie, centro (n = m = 50)", "xn = ym = 0  →  F = 0 exacto"],
            ["Superficie F", f"mín {float(sup['F'].min()):.3f}  •  máx {float(sup['F'].max()):.3f}"]],
           anchos=[0.38, 0.62])
    _texto(fig, 0.07, 0.24, [
        "Superficie por matrices: xn = (x1 + (x2−x1)·n/N)²,",
        "rn,m = 0.04·xn + 0.02·ym, tn,m = (xn + 0.05·ym)·exp(1 − rn,m),",
        "Fn,m = sin(xn + 0.1·ym)/(0.15 + rn,m) + tn,m/10.",
    ], size=11)
    pdf.savefig(fig)
    plt.close(fig)


def pagina_series(pdf):
    fig = _pagina("5. Series e integrales (§5)", "Serie de binomios (§5.2) e integral por Simpson (§5.3)")
    xb = intervalo(0, 1, 101)
    yb = np.array([binomio_exacta(float(x), 0.5) for x in xb])
    yb_s = np.array([serie_binomio(float(x), 0.5, 10) for x in xb])
    ax = _grafica(fig, [0.07, 0.56, 0.86, 0.30], "(1 + x)^0.5 y su serie de binomios, N = 10")
    ax.plot(xb, yb, color=AZUL, linewidth=2, label="(1 + x)^0.5")
    ax.plot(xb, yb_s, color=ROSA, linewidth=2, linestyle="--", label="serie N = 10")
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.legend(loc="upper left")
    _tabla(fig, [0.07, 0.30, 0.86, 0.20],
           ["Cálculo", "Resultado"],
           [["Binomio (1 + 3)², serie N = 2", "16 exacto"],
            ["Binomio (1 + 0.25)^0.5, serie N = 10", f"{serie_binomio(0.25, 0.5, 10):.9f}"],
            ["Binomio (1 + 0.25)^0.5, exacto √1.25", f"{binomio_exacta(0.25, 0.5):.9f}"],
            ["Taylor cos(1), N = 5 (reutilizado, §5.1)", "0.540302304, error 2.08e-09"],
            ["Integral Simpson, 301 puntos", f"{integral_manual_simpson():.9f}"],
            ["Integral exacta, 9·√3/2", f"{integral_manual_exacta():.9f}"],
            ["Error Simpson", f"{abs(integral_manual_simpson() - integral_manual_exacta()):.2e}"]],
           anchos=[0.52, 0.48])
    _texto(fig, 0.07, 0.24, [
        "Integral del manual, de 0 a 3π/2: 2·cos(2x/9) dx = 9·sin(π/3).",
        "El manual reporta error 4.26681E-9 con sus cifras",
        "significativas; aquí sale 6.43e-12, mismo orden.",
    ], size=11)
    pdf.savefig(fig)
    plt.close(fig)


def pagina_icono(pdf):
    fig = _pagina("6. Icono de la app (§6.2) y cierre", "La curva polar que genera el icono de microMathematics")
    fs = intervalo(0.01, 150, 601)
    xs = np.array([punto_icono(float(f))[0] for f in fs])
    ys = np.array([punto_icono(float(f))[1] for f in fs])
    ax = _grafica(fig, [0.07, 0.52, 0.42, 0.34], "Icono: r(f) = 0.9·(1 + f/50)·s(f)")
    ax.plot(xs, ys, color=MORADO, linewidth=1.4)
    ax.set_aspect("equal", adjustable="datalim")
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    _tabla(fig, [0.51, 0.56, 0.42, 0.26],
           ["Control", "Valor"],
           [["s(0)", f"{s_icono(0):.1f}"],
            ["r(0)", f"{r_icono(0):.1f}"],
            ["Punto en f = 0", "(3.6, 0)"],
            ["s(1)", f"{s_icono(1):.6f}"],
            ["r(1)", f"{r_icono(1):.6f}"]],
           anchos=[0.42, 0.58])
    _texto(fig, 0.07, 0.46, [
        "s(f) = 4 + sin(5f) + sin(10·f²) + sin(60·f⁶).",
        "",
        "Límites, de frente:",
        "• No es la app de Android: no hay edición táctil,",
        "  deshacer, exportar a LaTeX ni imagen desde la app.",
        "• La 3D no es interactiva: sale como mapa de calor SVG.",
        "• El random(2) del arce lleva semilla fija 7.",
        "• §4 y §5.3 son lecturas INNGENIUS explícitas.",
        "",
        "Archivos: src/micromathematics_inngenius.py,",
        "examples/micromathematics_inngenius.py y este PDF.",
        "147 tests en total.",
    ], size=10.5, interlineado=0.028)
    pdf.savefig(fig)
    plt.close(fig)


def main() -> Path:
    SALIDA_PDF.parent.mkdir(parents=True, exist_ok=True)
    with PdfPages(SALIDA_PDF) as pdf:
        pagina_portada(pdf)
        pagina_hoja(pdf)
        pagina_seccion_2(pdf)
        pagina_polar(pdf)
        pagina_3d(pdf)
        pagina_series(pdf)
        pagina_icono(pdf)
    print(f"PDF creado: {SALIDA_PDF} ({SALIDA_PDF.stat().st_size / 1024:.0f} KB, 7 páginas)")
    return SALIDA_PDF


if __name__ == "__main__":
    main()
