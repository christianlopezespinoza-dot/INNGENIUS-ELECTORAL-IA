# Área entre curvas — Crypto Area Engine (CAE)

Fuente: `docs/Area_entre_curvas.pdf`, 5 páginas escaneadas, compartido por
Christian el 2026-12-02. Resumen verificado página por página.

## 1. Teoría

- Dominio `[a, b]`, `f, g ∈ C([a,b])`, `f ≥ g`.
- Región: `R = {(x,y) | a ≤ x ≤ b, g(x) ≤ y ≤ f(x)}`.
  Nota: en la página 2 quedó escrito `g(x) = y ≤ f(x)`; lo correcto es
  `g(x) ≤ y ≤ f(x)`.
- Discretización: `Δxi = xi - xi-1`, `h(xi*) = f(xi*) - g(xi*)`,
  `ΔAi = [f - g] Δxi`.
- Suma de Riemann: `A(R) ≈ Σ [f(xi*) - g(xi*)] Δxi`.
- Límite: `||P|| → 0`, `A = ∫[a,b] [f - g] dx`.
- Caso general: `A = ∫ |f - g| dx`, y para curvas en y,
  `A = ∫ [c(y) - d(y)] dy`.

## 2. Traducción a Python — Crypto Area Engine

- `f = EMA9`, `g = EMA21`, `h = f - g`, `Δx = 1` por vela.
- `Area_Acumulada = rolling_sum(h, 50)`
- `Area_Absoluta = rolling_sum(|h|, 50)`
- `Dominancia = Area_Acumulada / Area_Absoluta`
- VWAP: `typical = (high + low + close)/3`,
  `VWAP = cumsum(typical·volume) / cumsum(volume)`,
  `f = close`, `g = VWAP`, Z-score del área acumulada:
  `Z > 2` → anomalía alcista, `Z < -2` → anomalía bajista.
  Es detección de anomalía, no prueba de manipulación.

## 3. Aplicaciones

| Aplicación | f(x) | g(x) | Área = |
|---|---|---|---|
| Tendencia | EMA9 | EMA21 | Fuerza tendencia |
| Manipulación | Precio BTC | VWAP | Desviación ballenas |
| Arbitraje | Precio Binance | Precio Coinbase | Ganancia acumulada |
| Divergencia | Precio | RSI/OBV | Divergencia acumulada |
| PnL | Precio entrada | Profit acumulado ∫ | — |

Área verde `f ≥ g` → LONG, área roja `f < g` → SHORT.
Squeeze = compresión de volatilidad, alerta de ruptura inminente.

## 4. Algoritmo completo para bot

Entrada: candles, fast=9, slow=21, window=50.

1. Calcular f, g, h = f - g
2. `delta_Ai = h * 1`
3. `Area_Acum = SUM(delta_Ai)` en ventana [a, b]
4. `Area_Abs = SUM(|delta_Ai|)`
5. `Dominancia = Area_Acum / Area_Abs`

- Dominancia > 0.8 → LONG fuerte HOLD
- Dominancia < -0.8 → SHORT fuerte HOLD
- |Dominancia| < 0.2 → SQUEEZE, prepara BREAKOUT
- 0.2 < |Dominancia| < 0.6 → DÉBIL, toma parciales

TradingView v6: `f=ta.ema(close,9)`, `g=ta.ema(close,21)`,
`area=math.sum(f-g,50)`.

## Estado

- PDF guardado en este proyecto el 2026-12-02, verificado por hash.
- Motor CAE programado el 2026-12-02 en `src/crypto_area_engine.py`,
  ejemplo en `examples/crypto_area_engine.py`, tests en
  `tests/test_crypto_area_engine.py` (11 tests nuevos, 40 en total).
  Salidas en `examples/salidas/`: `grafica_cae.svg`, `tabla_cae.csv`,
  `grafica_cae_vwap.svg`, `tabla_cae_vwap.csv`.
- Verificado con 120 velas SINTÉTICAS (subida 100 → ~146 y bajada),
  no con precios reales: área total Riemann 67.69, Simpson 69.57,
  dominancia final -1.0000 → SHORT fuerte, conteo LONG fuerte 82,
  DÉBIL 14, TENDENCIA MODERADA 9, SHORT fuerte 9, SQUEEZE 6.
  Precio vs VWAP: Z máx. 1.26, mín. -1.51, 0 velas con |Z| > 2.
- Para datos reales: sustituir `velas_sinteticas()` en el ejemplo
  por cierres/high/low/volume reales y volver a correrlo.
  Sistema v3.1, modo backtesting, riesgo alto, según el propio PDF.
  No es una señal para operar con dinero real.
- Cargador de velas reales (2026-12-02): `cargar_velas_csv` en
  `src/crypto_area_engine.py` y ejemplo `examples/cae_datos_reales.py`.
  Pon tu CSV en `data/velas_reales.csv` con encabezado
  `timestamp,open,high,low,close,volume` (también acepta nombres en
  español y separador `;`); se valida antes de calcular y se necesitan
  al menos 2 velas, ideal 50 o más para llenar la ventana del PDF.
  Verificado con `data/velas_ejemplo.csv`: reproduce los mismos
  resultados sintéticos (Riemann 67.69, Simpson 69.57, dominancia
  final -1.0). 6 tests nuevos en `tests/test_cae_datos_reales.py`,
  46 tests en total.
