"""Crypto Area Engine (CAE) — área entre curvas aplicada a crypto.

Fuente: docs/Area_entre_curvas.pdf (5 páginas, sistema v3.1, modo
backtesting, riesgo alto) y su resumen en docs/AREA_ENTRE_CURVAS.md.

Teoría (Fuenlabrada, Cálculo integral):
    A = ∫[a,b] [f - g] dx,  con h = f - g, ΔAi = h·Δx.
    En velas Δx = 1, así que el área es la suma de Riemann de h.

Traducción del PDF a Python (exacta, sin añadir indicadores):
    f = EMA9, g = EMA21, h = f - g
    Area_Acumulada = rolling_sum(h, 50)
    Area_Absoluta  = rolling_sum(|h|, 50)
    Dominancia     = Area_Acumulada / Area_Absoluta   (en [-1, 1])
    VWAP: typical = (high + low + close) / 3,
          VWAP = cumsum(typical·volume) / cumsum(volume),
          f = close, g = VWAP, Z = Z-score del área acumulada.

Señales del PDF:
    Dominancia >  0.8  -> LONG fuerte, HOLD
    Dominancia < -0.8  -> SHORT fuerte, HOLD
    |Dominancia| < 0.2 -> SQUEEZE, prepara BREAKOUT
    0.2 < |Dominancia| < 0.6 -> DÉBIL, toma parciales
    La banda 0.6-0.8 no tiene nombre en el PDF: aquí se marca
    TENDENCIA MODERADA (interpolación entre DÉBIL y FUERTE),
    no como una señal del PDF.

Advertencias que el propio PDF y el resumen ya marcan:
  * Z > 2 / Z < -2 es detección de ANOMALÍA, no prueba de
    manipulación.
  * Esto es BACKTESTING con datos sintéticos / históricos.
    No es una señal para operar con dinero real.
  * La ventana inicial usa ventana parcial (menos de 50 velas):
    la dominancia de las primeras velas es provisional.

Convenciones (documentadas para que los tests sean reproducibles):
  * EMA: alpha = 2 / (periodo + 1), semilla EMA[0] = precio[0].
  * rolling_sum: suma de los últimos `ventana` valores; al inicio,
    suma de los valores disponibles.
  * Z-score: (A - media(A)) / desv_poblacional(A) sobre la serie
    de área acumulada analizada; si la desviación es 0, Z = 0.
"""
from __future__ import annotations

import csv
from pathlib import Path

import numpy as np

VENTANA_ESTANDAR = 50
RAPIDA_ESTANDAR = 9
LENTA_ESTANDAR = 21


def ema(precios, periodo: int) -> np.ndarray:
    """Media móvil exponencial, alpha = 2 / (periodo + 1).

    Semilla: EMA[0] = precio[0]. Una serie constante devuelve
    esa constante; con periodo 1, EMA = precio (alpha = 1).
    """
    precios = np.asarray(precios, dtype=float)
    if len(precios) == 0:
        raise ValueError("EMA necesita al menos 1 precio")
    if periodo < 1:
        raise ValueError("El periodo de la EMA debe ser >= 1")
    if np.isnan(precios).any():
        raise ValueError("EMA no acepta NaN")
    alpha = 2.0 / (periodo + 1)
    out = np.empty_like(precios)
    out[0] = precios[0]
    for i in range(1, len(precios)):
        out[i] = alpha * precios[i] + (1 - alpha) * out[i - 1]
    return out


def _suma_movil(valores: np.ndarray, ventana: int) -> np.ndarray:
    """Suma móvil con ventana parcial al inicio (ver docstring)."""
    valores = np.asarray(valores, dtype=float)
    if ventana < 1:
        raise ValueError("La ventana debe ser >= 1")
    acumulado = np.concatenate([[0.0], np.cumsum(valores)])
    indices = np.arange(len(valores))
    inicios = np.maximum(0, indices - ventana + 1)
    return acumulado[indices + 1] - acumulado[inicios]


def area_entre_curvas(f, g, ventana: int = VENTANA_ESTANDAR) -> dict:
    """Área entre f y g: h, áreas móvil acumulada/absoluta y dominancia.

    A_total (Riemann, Δx = 1) = suma de h. La integral por Simpson
    de h se calcula en el ejemplo con integral_simpson, no aquí,
    para mantener este módulo sin dependencias internas.
    """
    f = np.asarray(f, dtype=float)
    g = np.asarray(g, dtype=float)
    if len(f) != len(g) or len(f) == 0:
        raise ValueError("f y g deben tener la misma longitud, >= 1")
    h = f - g
    area_acum = _suma_movil(h, ventana)
    area_abs = _suma_movil(np.abs(h), ventana)
    with np.errstate(divide="ignore", invalid="ignore"):
        dominancia = np.where(area_abs > 0, area_acum / area_abs, 0.0)
    return {
        "h": h,
        "area_acumulada": area_acum,
        "area_absoluta": area_abs,
        "dominancia": dominancia,
        "area_total_riemann": float(np.sum(h)),
        "ventana": int(ventana),
    }


def vwap(high, low, close, volume) -> np.ndarray:
    """VWAP acumulado: cumsum(typical·volume) / cumsum(volume)."""
    high = np.asarray(high, dtype=float)
    low = np.asarray(low, dtype=float)
    close = np.asarray(close, dtype=float)
    volume = np.asarray(volume, dtype=float)
    if not (len(high) == len(low) == len(close) == len(volume)):
        raise ValueError("high, low, close y volume deben tener la misma longitud")
    if len(close) == 0 or np.any(volume < 0):
        raise ValueError("VWAP necesita al menos 1 vela y volumen >= 0")
    vol_acum = np.cumsum(volume)
    if vol_acum[-1] == 0:
        raise ValueError("VWAP no está definido con volumen total 0")
    typical = (high + low + close) / 3.0
    return np.cumsum(typical * volume) / vol_acum


def z_score_serie(valores) -> np.ndarray:
    """Z-score (media 0, desv. poblacional 1) de una serie.

    Si la desviación es 0, devuelve ceros: no hay anomalía
    medible porque la serie no varía.
    """
    valores = np.asarray(valores, dtype=float)
    if len(valores) == 0:
        raise ValueError("Z-score necesita al menos 1 valor")
    media = float(np.mean(valores))
    desv = float(np.std(valores))
    if desv == 0:
        return np.zeros_like(valores)
    return (valores - media) / desv


def clasificar_dominancia(dominancia: float) -> str:
    """Señal del PDF para un valor de dominancia (ver docstring)."""
    d = float(dominancia)
    if d > 0.8:
        return "LONG fuerte — HOLD"
    if d < -0.8:
        return "SHORT fuerte — HOLD"
    if abs(d) < 0.2:
        return "SQUEEZE — prepara BREAKOUT"
    if abs(d) <= 0.6:
        return "DÉBIL — toma parciales"
    return "TENDENCIA MODERADA — entre DÉBIL y FUERTE (banda 0.6–0.8, sin nombre en el PDF)"


def backtest_dominancia(
    cierres,
    rapida: int = RAPIDA_ESTANDAR,
    lenta: int = LENTA_ESTANDAR,
    ventana: int = VENTANA_ESTANDAR,
) -> dict:
    """CAE completo sobre una serie de cierres: EMAs, área y señales.

    Causal: la señal de la vela i usa solo velas hasta i.
    No opera, no compra ni vende: solo clasifica cada vela.
    """
    cierres = np.asarray(cierres, dtype=float)
    if len(cierres) < 2:
        raise ValueError("El backtest necesita al menos 2 cierres")
    f = ema(cierres, rapida)
    g = ema(cierres, lenta)
    area = area_entre_curvas(f, g, ventana=ventana)
    senales = [clasificar_dominancia(float(d)) for d in area["dominancia"]]
    conteo: dict[str, int] = {}
    for s in senales:
        conteo[s] = conteo.get(s, 0) + 1
    return {
        "cierres": cierres,
        "ema_rapida": f,
        "ema_lenta": g,
        **area,
        "senales": senales,
        "conteo_senales": conteo,
        "rapida": int(rapida),
        "lenta": int(lenta),
    }


def anomalia_vwap(high, low, close, volume, umbral: float = 2.0) -> dict:
    """Precio vs VWAP: área entre close y VWAP, con Z-score.

    Devuelve el área, su Z-score y las velas con |Z| > umbral,
    marcadas como ANOMALÍA (no como manipulación probada).
    """
    v = vwap(high, low, close, volume)
    area = area_entre_curvas(close, v, ventana=len(close))
    z = z_score_serie(area["area_acumulada"])
    anomalas = [int(i) for i in range(len(z)) if abs(float(z[i])) > umbral]
    return {
        "vwap": v,
        "area": area,
        "z_score": z,
        "umbral": float(umbral),
        "velas_anomalas": anomalas,
        "n_anomalas": len(anomalas),
    }


# --- Velas reales: cargar un CSV OHLCV -------------------------------

_ALIAS_COLUMNAS = {
    "timestamp": "timestamp",
    "fecha": "timestamp",
    "date": "timestamp",
    "time": "timestamp",
    "open": "open",
    "apertura": "open",
    "high": "high",
    "maximo": "high",
    "max": "high",
    "low": "low",
    "minimo": "low",
    "min": "low",
    "close": "close",
    "cierre": "close",
    "volume": "volume",
    "volumen": "volume",
    "vol": "volume",
}


def cargar_velas_csv(ruta) -> dict:
    """Carga velas OHLCV desde un CSV, listas para el CAE.

    Formato esperado (primera fila = encabezado):
        timestamp,open,high,low,close,volume
        2026-12-01,100,101,99,100.5,1200
    `timestamp` y `open` son opcionales; `high`, `low`, `close` y
    `volume` son obligatorios. Se aceptan los nombres en español
    (fecha, apertura, maximo, minimo, cierre, volumen) y el
    separador puede ser coma o punto y coma.

    Valida, estilo Fuenlabrada (verificar antes de calcular):
    el archivo debe existir y tener al menos 2 velas, los números
    deben ser finitos, el volumen >= 0, y en cada vela
    high >= low, high >= close >= low (y lo mismo para open
    cuando viene). Si algo falla, levanta ValueError con el
    número de fila, no devuelve datos a medias.

    Devuelve un dict con `timestamp` (lista de str, o [] si no
    venía), `open`, `high`, `low`, `close`, `volume` (np.ndarray)
    y `n_velas`. No opera ni compra: solo prepara los datos
    para `backtest_dominancia` y `anomalia_vwap`.
    """
    ruta = Path(ruta)
    if not ruta.is_file():
        raise ValueError(f"No existe el archivo de velas: {ruta}")
    with ruta.open(newline="", encoding="utf-8-sig") as fh:
        muestra = fh.read(4096)
        fh.seek(0)
        try:
            delimitador = csv.Sniffer().sniff(muestra, delimiters=",;").delimiter
        except csv.Error:
            delimitador = ","
        lector = csv.DictReader(fh, delimiter=delimitador)
        if lector.fieldnames is None:
            raise ValueError(f"El CSV está vacío: {ruta}")
        columnas = {}
        for nombre in lector.fieldnames:
            clave = _ALIAS_COLUMNAS.get(nombre.strip().lower())
            if clave is not None:
                columnas[clave] = nombre
        faltantes = [c for c in ("high", "low", "close", "volume") if c not in columnas]
        if faltantes:
            raise ValueError(
                f"Al CSV le faltan las columnas: {', '.join(faltantes)} "
                f"(encontradas: {', '.join(lector.fieldnames)})"
            )
        filas = []
        for i, fila in enumerate(lector, start=2):
            if fila is None or all(v is None or str(v).strip() == "" for v in fila.values()):
                continue
            valores = {}
            for clave in ("open", "high", "low", "close", "volume"):
                if clave not in columnas:
                    continue
                crudo = fila.get(columnas[clave])
                if crudo is None or str(crudo).strip() == "":
                    raise ValueError(f"Fila {i}: falta el valor de {clave}")
                try:
                    valores[clave] = float(str(crudo).strip().replace(",", ".")
                                           if delimitador == ";" else str(crudo).strip())
                except ValueError:
                    raise ValueError(f"Fila {i}: {clave} no es un número ({crudo!r})") from None
                if not np.isfinite(valores[clave]):
                    raise ValueError(f"Fila {i}: {clave} no es finito ({crudo!r})")
            if valores["volume"] < 0:
                raise ValueError(f"Fila {i}: el volumen no puede ser negativo")
            if valores["high"] < valores["low"]:
                raise ValueError(f"Fila {i}: high ({valores['high']}) < low ({valores['low']})")
            for clave in ("close", "open"):
                if clave in valores and not (valores["low"] <= valores[clave] <= valores["high"]):
                    raise ValueError(
                        f"Fila {i}: {clave} ({valores[clave]}) fuera de [low, high]"
                    )
            marca = ""
            if "timestamp" in columnas:
                marca = str(fila.get(columnas["timestamp"]) or "").strip()
            filas.append((marca, valores))
    if len(filas) < 2:
        raise ValueError(
            f"El CAE necesita al menos 2 velas, el CSV trae {len(filas)}: {ruta}"
        )
    return {
        "timestamp": [marca for marca, _ in filas],
        "open": np.array([v.get("open", np.nan) for _, v in filas], dtype=float),
        "high": np.array([v["high"] for _, v in filas], dtype=float),
        "low": np.array([v["low"] for _, v in filas], dtype=float),
        "close": np.array([v["close"] for _, v in filas], dtype=float),
        "volume": np.array([v["volume"] for _, v in filas], dtype=float),
        "n_velas": len(filas),
    }
