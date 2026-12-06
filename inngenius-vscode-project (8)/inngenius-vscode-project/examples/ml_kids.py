"""Caso G — ML Kids: aprender ML jugando, Inngenius Kids 6-12.

Corre con:  python examples/ml_kids.py
Genera en examples/salidas/:
  - tabla_ml_kids.csv, grafica_ml_kids.svg

Fuente: mapa 'El mapa completo para aprender ML jugando',
edición Inngenius Kids 6-12 (docs/MAPA_ML_KIDS.md).
Datos del mapa: [2, 4, 6, 8, 10, 12], patrón +2, siguiente
dato 14, accuracy 92%, epochs 12/20.

Sigue los 5 pasos de la plantilla microMathematics:
intervalo -> función -> tabla -> análisis -> gráfica.
Control: la integral Simpson de f(x) = 2x + 2 en [0, 5] es
35 exactos; la derivada numérica de f es 2. El ajuste lineal
de los datos recupera y = 2x + 2 con R² = 1.0 y proyecta
f(6) = 14, el siguiente dato.
Límite: el 92% es dato del mapa, no se recompone en aciertos
sin el conteo de pruebas; los 12/20 epochs son vueltas de
práctica del mapa, no épocas de un entrenamiento real.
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
from ml_kids import (
    DATOS,
    accuracy_decimal,
    epochs_restantes,
    modelo,
    progreso_epochs,
    resumen_ml_kids,
    siguiente_dato,
    tasa_error,
    termino,
)

SALIDAS = Path(__file__).resolve().parent / "salidas"
SALIDAS.mkdir(exist_ok=True)


def caso_ml_kids():
    r = resumen_ml_kids()
    print("=== G) ML Kids — Aprender ML jugando, Inngenius Kids 6-12 ===")
    print("10 pasos: Training Data -> Pattern -> Prediction -> Model ->")
    print("  Accuracy -> Epochs -> Test -> Improve -> Play -> Inngenius")
    print(f"Datos (Training Data): {DATOS}")
    print(f"Patrón (Pattern): +{r['paso']:.0f} cada vez; modelo f(n) = 2*n + 2")
    print(f"Predicción (Prediction): siguiente dato, f(6) = {siguiente_dato():.0f}")
    print(f"Accuracy: {r['accuracy_porciento']:.0f}% = {accuracy_decimal():.2f} "
          f"(tasa de error {tasa_error():.2f}, dato del mapa)")
    print(f"Epochs: {r['epochs_hechos']}/{r['epochs_total']} = "
          f"{progreso_epochs():.0%} de práctica, faltan {epochs_restantes()}")
    print("Límite: el 92% no se recompone en aciertos sin el conteo "
          "de pruebas; f(6) = 14 es la predicción del patrón, no una garantía.")

    # Plantilla en 5 pasos, en [0, 5] (los 6 datos, n = 0..5).
    xs = intervalo(0, 5, 501)
    ys = np.array([modelo(float(x)) for x in xs])
    dx = float(xs[1] - xs[0])
    print(f"\nIntegral Simpson de f en [0, 5] = {integral_simpson(ys, dx):.6f} (exacto: 35)")
    print(f"Derivada numérica de f en n=2 = {derivada_numerica(modelo, 2.0):.6f} (exacto: 2)")
    print(f"f(n): min {analizar(xs, ys)['y_min']:.2f} | max {analizar(xs, ys)['y_max']:.2f} en n=5")
    ajuste = ajuste_lineal(
        np.array([0.0, 1.0, 2.0, 3.0, 4.0, 5.0]), np.array(DATOS)
    )
    print(f"Ajuste lineal de los datos: {ajuste['formula']}, R² = {ajuste['r2']:.4f}")
    print(f"  Proyección del ajuste para n=6: {ajuste['proyectar'](6.0):.0f} (igual que f(6))")
    with (SALIDAS / "tabla_ml_kids.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["n (paso)", "f(n) = 2*n + 2", "dato"])
        for n in range(6):
            w.writerow([f"{n:.6f}", f"{termino(n):.6f}", f"{DATOS[n]:.6f}"])
    graficar_svg(
        SALIDAS / "grafica_ml_kids.svg",
        xs,
        [("f(n) = 2n + 2", ys)],
        "ML Kids: f(n) = 2n + 2, datos [2, 4, 6, 8, 10, 12]",
    )
    print("-> tabla_ml_kids.csv y grafica_ml_kids.svg")


if __name__ == "__main__":
    caso_ml_kids()
