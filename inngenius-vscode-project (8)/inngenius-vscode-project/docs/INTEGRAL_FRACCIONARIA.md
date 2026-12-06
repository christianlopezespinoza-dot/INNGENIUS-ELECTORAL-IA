# Caso I — Integral fraccionaria: los α negativos de la lámina de LiNeΔX

## Qué faltaba

La lámina `02-derivada-fraccionaria-linedeltax.jpg`, Sección 2, grafica
`D^α(x²/2)` para **α = 1, 0.5, 0, -0.5, -1**, en x de 0 a 8. El Caso D solo
programó α en [0, 2]: `derivada_fraccionaria_xp` rechaza α < 0 y
`derivada_fraccionaria_seno` también. Los dos valores negativos son
integrales fraccionarias (definición 4 de la lámina, Cauchy, para ν < 0)
y no estaban programados. Este caso los programa con la misma plantilla
de 5 pasos de microMathematics.

## La fórmula

Con f(x) = x²/2:

```
D^α f(x) = x^(2-α) / Γ(3-α),   para -1 <= α <= 2
```

## Números verificados

| α | D^α f(1) | D^α f(2) |
|---|----------|----------|
| 1 | 1.0 | 2.0 (= f'(x) = x) |
| 0.5 | 0.752252778 | 2.127692162 (Caso D) |
| 0 | 0.5 | 2.0 (= f) |
| -0.5 | 0.300901111 = 1/Γ(3.5) | 1.702153730 = 2^2.5/Γ(3.5) |
| -1 | 0.166666667 = 1/6 | 1.333333333 = 4/3 |

- α = -1 es la integral ordinaria: D^-1 f(x) = x³/6 = ∫₀ˣ f(t) dt.
  En x = 8 da 512/6 = 85.333333333.
- α = -0.5 en x = 2 da 1.702153730, que es también ∫₀² D^0.5 f:
  integrar la derivada media devuelve la integral media.
- Controles: integral Simpson de f en [0, 2] = 1.333333333 = D^-1 f(2);
  derivada numérica de D^-1 f en x = 2 = 2.000000000 = f(2);
  composición D^0.5(D^-0.5 f) = f en x = 1 y x = 2;
  ajuste lineal de la curva α = 1 recupera y = x con R² = 1.0.

Para sin(x), serie término a término con límite inferior 0:

- D^-1 sin(1) = 1 - cos(1) = **0.459697694**; D^-1 sin(2) = 1.416146837.
- D^-0.5 sin(1) = **0.669684260**; D^-0.5 sin(2) = 1.299950344.

## Corrección a la lámina, dicha de frente

La Sección 3 afirma `D^α sin(x) = sin(x + α·π/2)`. Eso vale con límite
inferior -∞ (derivada de Liouville/Weyl). Con límite inferior 0, que es
lo que usa la serie de Riemann-Liouville de este proyecto:

- D^-1 sin(x) = 1 - cos(x), no -cos(x). En x = 1: RL da 0.459697694 y
  la fase da -0.540302306. **Difieren en exactamente 1**, la constante
  de integrar desde 0.
- D^-0.5 sin(1): RL da 0.669684260 y la fase sin(1 - π/4) da 0.212958415.

La fórmula de la fase no se borra: se programa como `d_alpha_seno_fase`
para compararla, y la diferencia queda medida en `diferencia_fase_rl_seno`.
Para f(x) = x²/2 no hay este problema, porque f(0) = 0 y f'(0) = 0.

## Archivos

- `src/integral_fraccionaria.py` — `d_alpha_x2_medio`, `d_alpha_seno_rl`,
  `d_alpha_seno_fase`, `diferencia_fase_rl_seno`, `resumen_integral_fraccionaria`.
- `examples/integral_fraccionaria.py` — las 5 curvas α = 1, 0.5, 0, -0.5, -1
  en [0, 8], como la gráfica de la Sección 2.
- `tests/test_integral_fraccionaria.py` — 9 tests nuevos.
- Salidas en `examples/salidas/`: `tabla_integral_fraccionaria.csv` y
  `grafica_integral_fraccionaria.svg`.

**111 tests en total, 9 nuevos del Caso I.**
