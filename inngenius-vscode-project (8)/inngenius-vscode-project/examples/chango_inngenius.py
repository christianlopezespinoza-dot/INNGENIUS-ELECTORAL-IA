"""Caso H — De Chango a Inngenius: el mapa del dueño de negocio con IA.

Corre con:  python examples/chango_inngenius.py
Genera en examples/salidas/:
  - tabla_chango_inngenius.csv, grafica_chango_inngenius.svg

Fuente: mapa 'De Chango a Inngenius' (docs/MAPA_CHANGO_A_INNGENIUS.md).
Datos del mapa: 10 niveles, 10 puntos por nivel, 100 puntos en total,
flujo IDEA -> INVESTIGAR -> ESQUEMA -> PUBLICAR, automatiza 1 tarea diaria.

Sigue los 5 pasos de la plantilla microMathematics:
intervalo -> función -> tabla -> análisis -> gráfica.
Control: la integral Simpson de p(x) = 10x en [0, 10] es
500 exactos; la derivada numérica de p es 10. El ajuste lineal
de los puntos recupera y = 10x + 0 con R² = 1.0 y proyecta
p(10) = 100, la meta del mapa.
Límite: llegar a 100 puntos es la meta del mapa, no una garantía
de resultado de negocio; el 25% por paso del flujo es un reparto
equitativo, no un dato del mapa.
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
from chango_inngenius import (
    FLUJO,
    NIVELES,
    avance_flujo,
    modelo,
    progreso,
    puntos,
    puntos_restantes,
    resumen_chango,
    tareas_automatizadas,
)

SALIDAS = Path(__file__).resolve().parent / "salidas"
SALIDAS.mkdir(exist_ok=True)


def caso_chango_inngenius():
    r = resumen_chango()
    print("=== H) De Chango a Inngenius — El mapa del dueño de negocio con IA ===")
    print("10 niveles: " + " -> ".join(NIVELES))
    print(f"Puntos: p(n) = 10*n; p(0) = {puntos(0):.0f}, "
          f"p(5) = {puntos(5):.0f}, p(10) = {puntos(10):.0f} (meta)")
    print(f"Progreso en nivel 5: {progreso(5):.0%} | "
          f"en nivel 7 faltan {puntos_restantes(7):.0f} puntos")
    print("Flujo: " + " -> ".join(FLUJO)
          + f"; tras ESQUEMA van {avance_flujo(2):.0%} del flujo")
    print(f"Automatiza 1 tarea diaria: 7 días -> {tareas_automatizadas(7)} "
          f"tareas; 30 días -> {tareas_automatizadas(30)} tareas")
    print("Límite: 100 puntos es la meta del mapa, no una garantía; "
          "el 25% por paso del flujo es reparto equitativo, no dato del mapa.")

    # Plantilla en 5 pasos, en [0, 10] (los 10 niveles).
    xs = intervalo(0, 10, 501)
    ys = np.array([modelo(float(x)) for x in xs])
    dx = float(xs[1] - xs[0])
    print(f"\nIntegral Simpson de p en [0, 10] = {integral_simpson(ys, dx):.6f} (exacto: 500)")
    print(f"Derivada numérica de p en n=5 = {derivada_numerica(modelo, 5.0):.6f} (exacto: 10)")
    print(f"p(n): min {analizar(xs, ys)['y_min']:.2f} | max {analizar(xs, ys)['y_max']:.2f} en n=10")
    ajuste = ajuste_lineal(
        np.array([float(n) for n in range(11)]),
        np.array([puntos(n) for n in range(11)]),
    )
    print(f"Ajuste lineal de los puntos: {ajuste['formula']}, R² = {ajuste['r2']:.4f}")
    print(f"  Proyección del ajuste para n=10: {ajuste['proyectar'](10.0):.0f} (igual que p(10))")
    with (SALIDAS / "tabla_chango_inngenius.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["n (nivel)", "p(n) = 10*n", "nivel"])
        for n in range(11):
            w.writerow([f"{n:.6f}", f"{puntos(n):.6f}", NIVELES[n - 1] if n > 0 else "Chango (inicio)"])
    graficar_svg(
        SALIDAS / "grafica_chango_inngenius.svg",
        xs,
        [("p(n) = 10n", ys)],
        "De Chango a Inngenius: p(n) = 10n, 100 puntos en 10 niveles",
    )
    print("-> tabla_chango_inngenius.csv y grafica_chango_inngenius.svg")


if __name__ == "__main__":
    caso_chango_inngenius()
