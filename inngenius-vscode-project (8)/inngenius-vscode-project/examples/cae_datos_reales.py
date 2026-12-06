"""Ejemplo — CAE con tus velas reales (CSV OHLCV).

Corre con:  python examples\\cae_datos_reales.py [ruta_csv]
Por defecto busca data\\velas_reales.csv en la raíz del proyecto.

Formato del CSV (primera fila = encabezado):
    timestamp,open,high,low,close,volume
    2026-12-01,100,101,99,100.5,1200
`timestamp` y `open` son opcionales; también se aceptan los
nombres en español (fecha, apertura, maximo, minimo, cierre,
volumen) y el separador punto y coma. Lo valida
`cargar_velas_csv` en src/crypto_area_engine.py antes de
calcular nada.

Si no existe el archivo, este ejemplo NO inventa precios para
el backtest: genera data/velas_ejemplo.csv con las 120 velas
sintéticas de examples/crypto_area_engine.py, solo para que
veas el formato, y corre el CAE sobre ese ejemplo.

Advertencias: necesitas al menos 50 velas para llenar la
ventana 50 del PDF; con menos, la dominancia de las primeras
velas es provisional. Esto es backtesting, no una señal para
operar con dinero real.
"""
import csv
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from crypto_area_engine import (
    anomalia_vwap,
    backtest_dominancia,
    cargar_velas_csv,
)
from graficas_micromathematics import graficar_svg, integral_simpson

RAIZ = Path(__file__).resolve().parents[1]
SALIDAS = Path(__file__).resolve().parent / "salidas"
SALIDAS.mkdir(exist_ok=True)


def generar_ejemplo(ruta: Path) -> Path:
    """Crea data/velas_ejemplo.csv con las velas sintéticas conocidas."""
    import importlib.util

    spec = importlib.util.spec_from_file_location(
        "ejemplo_cae_sintetico",
        Path(__file__).resolve().parent / "crypto_area_engine.py",
    )
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    t, close, high, low, volume = modulo.velas_sinteticas()
    ruta.parent.mkdir(parents=True, exist_ok=True)
    with ruta.open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["timestamp", "open", "high", "low", "close", "volume"])
        for i in range(len(t)):
            w.writerow([f"vela-{int(i)}", f"{float(close[i]):.4f}",
                        f"{float(high[i]):.4f}", f"{float(low[i]):.4f}",
                        f"{float(close[i]):.4f}", f"{float(volume[i]):.2f}"])
    return ruta


def correr(ruta_csv: Path):
    v = cargar_velas_csv(ruta_csv)
    print(f"Velas cargadas: {v['n_velas']} desde {ruta_csv}")
    if v["n_velas"] < 50:
        print("Aviso: menos de 50 velas, la ventana 50 del PDF aún no "
              "se llena; la dominancia inicial es provisional.")
    r = backtest_dominancia(v["close"])
    print(f"Área total (Riemann) = {r['area_total_riemann']:.2f}")
    print(f"Área total (Simpson) = {integral_simpson(r['h'], dx=1.0):.2f}")
    print(f"Dominancia final = {float(r['dominancia'][-1]):.4f} -> {r['senales'][-1]}")
    print("Conteo de señales:")
    for senal, n in sorted(r["conteo_senales"].items(), key=lambda kv: -kv[1]):
        print(f"  {senal}: {n} velas")
    a = anomalia_vwap(v["high"], v["low"], v["close"], v["volume"])
    z = a["z_score"]
    print(f"VWAP final = {float(a['vwap'][-1]):.2f} | close final = {float(v['close'][-1]):.2f}")
    print(f"Velas con |Z| > 2: {a['n_anomalas']} de {v['n_velas']} -> {a['velas_anomalas'][:10]}")
    print("Eso es detección de anomalía, no prueba de manipulación.")
    t = np.arange(v["n_velas"], dtype=float)
    with (SALIDAS / "tabla_cae_reales.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["vela", "timestamp", "close", "EMA9", "EMA21",
                    "h = EMA9-EMA21", "area_acumulada_50", "dominancia", "senal"])
        for i in range(v["n_velas"]):
            w.writerow([int(i), v["timestamp"][i], f"{float(v['close'][i]):.4f}",
                        f"{float(r['ema_rapida'][i]):.4f}", f"{float(r['ema_lenta'][i]):.4f}",
                        f"{float(r['h'][i]):.4f}", f"{float(r['area_acumulada'][i]):.4f}",
                        f"{float(r['dominancia'][i]):.4f}", r["senales"][i]])
    graficar_svg(
        SALIDAS / "grafica_cae_reales.svg", t,
        [("close", v["close"]), ("EMA9 (f)", r["ema_rapida"]), ("EMA21 (g)", r["ema_lenta"])],
        f"CAE — EMA9 vs EMA21 ({v['n_velas']} velas reales)",
    )
    print("-> tabla_cae_reales.csv y grafica_cae_reales.svg")
    print("Advertencia: backtesting. No es una señal para operar con dinero real.")


if __name__ == "__main__":
    ruta = Path(sys.argv[1]) if len(sys.argv) > 1 else RAIZ / "data" / "velas_reales.csv"
    if not ruta.is_file():
        ejemplo = RAIZ / "data" / "velas_ejemplo.csv"
        print(f"No encontré {ruta}")
        print("Formato: timestamp,open,high,low,close,volume")
        print(f"Genero {ejemplo} solo para ver el formato y corro el CAE sobre él.")
        ruta = generar_ejemplo(ejemplo)
    correr(ruta)
