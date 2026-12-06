"""Ejemplo — Crypto Area Engine (CAE), área entre curvas.

Corre con:  python examples/crypto_area_engine.py
Genera en examples/salidas/:
  - grafica_cae.svg, tabla_cae.csv
  - grafica_cae_vwap.svg, tabla_cae_vwap.csv

Datos SINTÉTICOS y deterministas (no son precios reales):
120 velas, subida de 100 a ~146 y luego bajada, con una onda
senoidal. Sirven para verificar el motor y el backtesting,
no para operar. El PDF es sistema v3.1, modo backtesting,
riesgo alto.

Casos:
  C1) EMA9 vs EMA21: área entre curvas, dominancia (ventana 50)
      y señales LONG / SHORT / SQUEEZE / DÉBIL.
  C2) Precio vs VWAP: área entre close y VWAP, Z-score y velas
      con |Z| > 2, marcadas como ANOMALÍA, no como manipulación.

Sigue los mismos 5 pasos de la plantilla microMathematics:
intervalo -> función -> tabla -> análisis -> proyección NO:
aquí la proyección es el backtest (clasificar cada vela),
no un ajuste lineal.
"""
import csv
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from crypto_area_engine import anomalia_vwap, backtest_dominancia
from graficas_micromathematics import (
    analizar,
    exportar_csv,
    graficar_svg,
    integral_simpson,
)

SALIDAS = Path(__file__).resolve().parent / "salidas"
SALIDAS.mkdir(exist_ok=True)


def velas_sinteticas(n: int = 120):
    """120 velas deterministas: subida, luego bajada, con onda."""
    t = np.arange(n, dtype=float)
    subida = 100 + 0.8 * t + 3 * np.sin(t / 6)
    bajada = 148 - 0.8 * (t - 60) + 3 * np.sin(t / 6)
    close = np.where(t < 60, subida, bajada)
    high = close * 1.005 + 0.5
    low = close * 0.995 - 0.5
    volume = 1000 + 200 * np.sin(t / 9) + 5 * t
    return t, close, high, low, volume


def caso_c1():
    print("=== C1) CAE: EMA9 vs EMA21, ventana 50, 120 velas sintéticas ===")
    t, close, _, _, _ = velas_sinteticas()
    r = backtest_dominancia(close)
    h = r["h"]
    # Análisis estándar: Simpson de h en [0, 119], Δx = 1.
    simpson = integral_simpson(h, dx=1.0)
    print(f"Área total (Riemann, Δx=1) = {r['area_total_riemann']:.2f}")
    print(f"Área total (Simpson)       = {simpson:.2f}")
    print(f"Dominancia final = {float(r['dominancia'][-1]):.4f} -> {r['senales'][-1]}")
    print(f"Dominancia máx.  = {float(np.max(r['dominancia'])):.4f} | mín. = {float(np.min(r['dominancia'])):.4f}")
    a = analizar(t, close)
    print(f"Cierre: min {a['y_min']:.2f} | max {a['y_max']:.2f} | media {a['media']:.2f}")
    print("Conteo de señales:")
    for senal, n in sorted(r["conteo_senales"].items(), key=lambda kv: -kv[1]):
        print(f"  {senal}: {n} velas")
    print("Advertencia: datos sintéticos, backtesting. No es una señal real.")
    with (SALIDAS / "tabla_cae.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["vela", "close", "EMA9", "EMA21", "h = EMA9-EMA21", "area_acumulada_50", "dominancia", "senal"])
        for i in range(len(t)):
            w.writerow([
                int(i), f"{float(close[i]):.4f}", f"{float(r['ema_rapida'][i]):.4f}",
                f"{float(r['ema_lenta'][i]):.4f}", f"{float(h[i]):.4f}",
                f"{float(r['area_acumulada'][i]):.4f}", f"{float(r['dominancia'][i]):.4f}",
                r["senales"][i],
            ])
    graficar_svg(
        SALIDAS / "grafica_cae.svg",
        t,
        [("close", close), ("EMA9 (f)", r["ema_rapida"]), ("EMA21 (g)", r["ema_lenta"])],
        "CAE — EMA9 vs EMA21 (120 velas sintéticas)",
    )
    print("-> tabla_cae.csv y grafica_cae.svg")
    return t, close


def caso_c2(t, close, high, low, volume):
    print("\n=== C2) Precio vs VWAP: área, Z-score, |Z| > 2 = ANOMALÍA ===")
    r = anomalia_vwap(high, low, close, volume)
    z = r["z_score"]
    print(f"VWAP final = {float(r['vwap'][-1]):.2f} | close final = {float(close[-1]):.2f}")
    print(f"Área total close-VWAP (Riemann) = {r['area']['area_total_riemann']:.2f}")
    print(f"Z-score: máx. {float(np.max(z)):.2f} | mín. {float(np.min(z)):.2f}")
    print(f"Velas con |Z| > 2: {r['n_anomalas']} de {len(close)} -> {r['velas_anomalas'][:10]}")
    print("Eso es detección de anomalía, no prueba de manipulación.")
    exportar_csv(SALIDAS / "tabla_cae_vwap.csv", t, r["vwap"], "VWAP")
    graficar_svg(
        SALIDAS / "grafica_cae_vwap.svg",
        t,
        [("close", close), ("VWAP", r["vwap"])],
        "CAE — Precio vs VWAP (120 velas sintéticas)",
    )
    print("-> tabla_cae_vwap.csv y grafica_cae_vwap.svg")


if __name__ == "__main__":
    t, close = caso_c1()
    _, _, high, low, volume = velas_sinteticas()
    caso_c2(t, close, high, low, volume)
    print(f"\nListo. Salidas en: {SALIDAS}")
    print("Para usar tus datos reales: sustituye velas_sinteticas() por")
    print("tus cierres/high/low/volume y vuelve a correr este ejemplo.")
