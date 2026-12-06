"""Caso K — F1 Fractional Bot V12.

Corre con:  python examples/f1_fractional_bot.py
Genera en examples/salidas/:
  - tabla_f1_fractional_bot.csv
  - grafica_f1_fractional_bot_precio.svg (close, EMA9, EMA21)
  - grafica_f1_fractional_bot_score.svg (score y dominancia, en [-1, 1])

Datos SINTÉTICOS y deterministas, las mismas 120 velas del CAE
(subida de 100 a ~146 y luego bajada, con onda senoidal), para
comparar el bot con el CAE en la misma serie. No son precios
reales y el bot no opera: solo clasifica cada vela.

Sigue los 5 pasos de la plantilla microMathematics:
intervalo -> función -> tabla -> análisis -> gráfica.
Controles: serie constante da v_frac = 0; recta +1 por vela da
v_frac = sqrt(11)/Gamma(1.5) = 3.742410; y = u^2/2 da
v_frac = 11^1.5/Gamma(2.5) = 27.444342 en u = 11.
Límite: backtesting sintético. Ver docs/F1_FRACTIONAL_BOT.md.
"""
import csv
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from crypto_area_engine import backtest_dominancia
from f1_fractional_bot import VENTANA, bot_v12, velocidad_fraccionaria
from graficas_micromathematics import analizar, graficar_svg, integral_simpson

SALIDAS = Path(__file__).resolve().parent / "salidas"
SALIDAS.mkdir(exist_ok=True)


def velas_sinteticas(n: int = 120):
    """Las mismas 120 velas sintéticas del ejemplo del CAE."""
    t = np.arange(n, dtype=float)
    subida = 100 + 0.8 * t + 3 * np.sin(t / 6)
    bajada = 148 - 0.8 * (t - 60) + 3 * np.sin(t / 6)
    close = np.where(t < 60, subida, bajada)
    return t, close


def caso_bot_v12():
    print("=== K) F1 Fractional Bot V12 — 120 velas sintéticas (las del CAE) ===")
    t, close = velas_sinteticas()
    r = bot_v12(close)
    score = r["score"]
    idx = np.arange(VENTANA - 1, len(t))
    for i in (11, 30, 59, 60, 90, 119):
        print(
            f"Vela {i:3d}: close {float(close[i]):7.2f} | "
            f"dominancia {float(r['dominancia'][i]):+.4f} | "
            f"v_frac {float(r['v_frac'][i]):+7.4f} | "
            f"score {float(score[i]):+.4f} -> {r['senales'][i]}"
        )
    print(f"Score final = {float(score[-1]):+.4f} -> {r['senales'][-1]}")
    print(f"Score: min {float(np.nanmin(score)):+.4f} | max {float(np.nanmax(score)):+.4f} | media {float(np.nanmean(score)):+.4f}")
    print(f"Integral Simpson del score (velas 11..119) = {integral_simpson(score[VENTANA - 1 :], dx=1.0):.4f}")
    a = analizar(t, close)
    print(f"Cierre: min {a['y_min']:.2f} | max {a['y_max']:.2f} | media {a['media']:.2f}")
    print("Conteo de señales (109 velas evaluadas):")
    for senal, n in sorted(r["conteo_senales"].items(), key=lambda kv: -kv[1]):
        print(f"  {senal}: {n} velas")
    print("En la vela 90 el CAE todavía marca dominancia +0.55 (LONG) y el")
    print("fraccionario ya es -0.82: el bot queda NEUTRAL en el giro, no LONG.")
    print("Advertencia: datos sintéticos, backtesting. No es una señal real.")
    with (SALIDAS / "tabla_f1_fractional_bot.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["vela", "close", "EMA9", "EMA21", "dominancia", "v_frac", "s_frac", "score", "senal"])
        for i in range(len(t)):
            w.writerow([
                int(i),
                f"{float(close[i]):.4f}",
                f"{float(r['ema_rapida'][i]):.4f}",
                f"{float(r['ema_lenta'][i]):.4f}",
                f"{float(r['dominancia'][i]):.4f}",
                "" if np.isnan(r['v_frac'][i]) else f"{float(r['v_frac'][i]):.4f}",
                "" if np.isnan(r['s_frac'][i]) else f"{float(r['s_frac'][i]):.4f}",
                "" if np.isnan(score[i]) else f"{float(score[i]):.4f}",
                r["senales"][i],
            ])
    graficar_svg(
        SALIDAS / "grafica_f1_fractional_bot_precio.svg",
        t,
        [("close", close), ("EMA9 (f)", r["ema_rapida"]), ("EMA21 (g)", r["ema_lenta"])],
        "F1 Fractional Bot V12 — Precio, EMA9 y EMA21 (120 velas sintéticas)",
    )
    graficar_svg(
        SALIDAS / "grafica_f1_fractional_bot_score.svg",
        idx,
        [("score", score[VENTANA - 1 :]), ("dominancia", r["dominancia"][VENTANA - 1 :])],
        "F1 Fractional Bot V12 — Score y dominancia (velas 11..119)",
    )
    print("-> tabla_f1_fractional_bot.csv y las 2 gráficas")
    # Controles, estilo Fuenlabrada, impresos para verificar a mano.
    print("\nControles:")
    print(f"  constante 100: v_frac = {velocidad_fraccionaria(np.full(12, 100.0))['v_frac']:.6f} (exacto: 0)")
    print(f"  recta +1: v_frac = {velocidad_fraccionaria(100 + np.arange(12, dtype=float))['v_frac']:.6f} (exacto: 3.742410)")
    print(f"  y = u^2/2: v_frac = {velocidad_fraccionaria(np.array([x ** 2 / 2 for x in range(12)], dtype=float))['v_frac']:.6f} (exacto: 27.444342)")


if __name__ == "__main__":
    caso_bot_v12()
