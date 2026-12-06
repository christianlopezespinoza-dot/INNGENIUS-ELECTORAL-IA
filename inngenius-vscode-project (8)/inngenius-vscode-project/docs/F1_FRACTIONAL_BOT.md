# Caso K — F1 Fractional Bot V12

Fuente: `assets/imagenes/05-f1-fractional-bot-v12.jpg`, compartida por
Christian el 2026-12-06. Monoplaza de F1 en blanco dentro de un
círculo dorado, espiral de Fibonacci arriba a la derecha y velas
japonesas abajo, con el texto "F1 FRACTIONAL BOT V12".

## Qué es

Un bot que clasifica cada vela, no que opera. Une dos piezas ya
programadas en INNGENIUS:

1. **Derivada fraccionaria (Caso D).** `D^0.5` de una potencia,
   `D^α x^p = Γ(p+1)/Γ(p+1-α) · x^(p-α)`.
2. **Área entre curvas (Crypto Area Engine).** EMA9 (f) vs EMA21 (g),
   ventana 50, dominancia en `[-1, 1]`.

**V12 = ventana de 12 velas.** Es el número de velas que el bot
mira hacia atrás en cada vela. No es una versión de software que
venga de fuera.

## La fórmula

En cada vela `i >= 11`, ajuste por mínimos cuadrados a los
últimos 12 cierres, relativos al primer cierre de la ventana:

```
y(u) = a·u² + b·u,   u = 0..11,   y = cierre - cierre[i-11]
```

Sin término constante, porque `y(0) = 0` por construcción.
La velocidad fraccionaria es la derivada fraccionaria de ese
ajuste en `u = 11`, con `α = 0.5`:

```
v_frac = a · Γ(3)/Γ(2.5) · 11^1.5 + b · Γ(2)/Γ(1.5) · 11^0.5
s_frac = tanh(v_frac / 3.0)
S      = 0.5 · dominancia + 0.5 · s_frac
```

Los pesos `0.5 / 0.5`, la escala `3.0` y los umbrales `0.6 / 0.2`
son construcción propia de INNGENIUS, no vienen de la imagen
ni del PDF del CAE. Se dejan escritos aquí para que se puedan
cambiar con números, no con intuición.

## Señales

| Score S | Señal |
|---|---|
| S > 0.6 | LONG fuerte — HOLD |
| S < -0.6 | SHORT fuerte — HOLD |
| \|S\| < 0.2 | NEUTRAL — SQUEEZE, espera |
| 0.2 ≤ S ≤ 0.6 | TENDENCIA MODERADA LONG |
| -0.6 ≤ S ≤ -0.2 | TENDENCIA MODERADA SHORT |

## Resultados con las 120 velas sintéticas del CAE

Las mismas 120 velas del ejemplo del CAE (subida de 100 a ~146
y luego bajada), para comparar en la misma serie. 109 velas
evaluadas (las primeras 11 no tienen 12 velas atrás).

| Vela | Close | Dominancia | v_frac | Score | Señal |
|---|---|---|---|---|---|
| 11 | 111.70 | +1.0000 | +3.6072 | +0.9172 | LONG fuerte |
| 30 | 121.12 | +1.0000 | +2.4228 | +0.8341 | LONG fuerte |
| 59 | 146.01 | +1.0000 | +1.2478 | +0.6967 | LONG fuerte |
| 60 | 146.37 | +1.0000 | +1.2117 | +0.6916 | LONG fuerte |
| 90 | 125.95 | +0.5465 | -3.4339 | -0.1348 | NEUTRAL |
| 119 | 103.30 | -1.0000 | -1.3312 | -0.7084 | SHORT fuerte |

Conteo: LONG fuerte 51, TENDENCIA MODERADA LONG 11,
NEUTRAL 19, TENDENCIA MODERADA SHORT 11, SHORT fuerte 17.
Integral Simpson del score (velas 11..119) = 30.691415.

**El giro de la vela 90 es el punto del caso:** el CAE todavía
marca dominancia +0.55 (porque las EMA van con retraso) y el
fraccionario ya es -0.82. El bot no se queda LONG: queda
NEUTRAL. El fraccionario reacciona antes que el área.

## Controles

- Serie constante 100: `a = b = 0`, `v_frac = 0`.
- Recta +1 por vela: `v_frac = √11 / Γ(1.5) = 3.742410`.
- `y = u²/2`: `v_frac = 11^1.5 / Γ(2.5) = 27.444342`, exacto
  por la fórmula analítica del Caso D.

## Límites, de frente

- **"F1" en el nombre es la identidad del logo**, no un dato
  de F1 que entre en la fórmula. Los datos de F1 de Christian
  (pole de Hadjar 1:23.956, frenadas en Yas Marina) están en
  `workspace/f1/`, no en este caso.
- **Backtesting sintético, no señal para operar con dinero real.**
  Las 120 velas son una subida y una bajada inventadas para
  verificar el motor, igual que en el CAE.
- La señal es causal: la vela `i` usa solo velas hasta `i`.
  Cambiar la última vela no cambia la señal anterior (test).
- Si tus cierres reales tienen otra escala o volatilidad, la
  escala `3.0` y los umbrales se deben recalibrar con tus datos,
  no usarse tal cual. El CAE ya tiene cargador de CSV real
  (`cargar_velas_csv`); este bot acepta cualquier serie de
  cierres, así que el siguiente paso natural es correrlo con
  tus velas reales.

## Archivos

- `src/f1_fractional_bot.py` — el bot: ajuste, `v_frac`, score y señales.
- `examples/f1_fractional_bot.py` — ejemplo con las 120 velas sintéticas.
- `tests/test_f1_fractional_bot.py` — 9 tests nuevos.
- Salidas en `examples/salidas/`: `tabla_f1_fractional_bot.csv`,
  `grafica_f1_fractional_bot_precio.svg` y
  `grafica_f1_fractional_bot_score.svg`.

**129 tests en total, 9 nuevos del Caso K.**
