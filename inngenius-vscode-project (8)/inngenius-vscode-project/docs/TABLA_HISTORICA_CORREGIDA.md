# Caso L — Tabla histórica corregida y seno fraccionario con leyenda correcta

## Qué faltaba

La lámina `02-derivada-fraccionaria-linedeltax.jpg` ya estaba programada en
sus fórmulas principales: el Caso D cubrió `D^α(x²/2)` con α en [0, 2] y
`D^α sin(x)`, el Caso I los α negativos y el Caso J la diferencia
Caputo vs Riemann-Liouville. Lo que quedaba sin corregir era la tabla
central y la gráfica derecha, tal como Christian las describió el
2026-12-06:

1. **Nombres mal escritos** por la IA que generó la imagen: "Laprôix"
   y "Léonville".
2. **Cauchy sin ∫**: a su fórmula le falta el signo de integral, y el
   denominador que se lee, `Γ(-α)`, no corresponde a una integral de
   orden ν > 0.
3. **Laurent con símbolos faltantes**: su fila está deformada.
4. **Seno con leyenda invertida**: en la gráfica derecha, la curva que
   en `x = 0` vale 1 se etiqueta como α = 0 y la que vale 0 como α = 1.
5. **La fase `sin(x + α·π/2)`** se presenta como si fuera la derivada
   de Riemann-Liouville con límite 0. En `x = 0` eso falla por
   `0.707106781`, no por un redondeo.

## La tabla corregida

| Autor | Año | Fórmula correcta |
|---|---|---|
| Lacroix | 1819 | `D^ν x^m = Γ(m+1)/Γ(m+1-ν) · x^(m-ν)` |
| Liouville | 1832 | `D^α e^(a·x) = a^α · e^(a·x)`; `D^ν x^(-a) = (-1)^ν · Γ(a+ν)/Γ(a) · x^(-a-ν)` |
| Laurent | 1884 | `_c D^ν f(x) = Γ(ν+1)/(2πi) ∮_C f(z)/(z-x)^(ν+1) dz` |
| Cauchy | 1823 | `I^ν f(x) = 1/Γ(ν) ∫_a^x (x-t)^(ν-1) f(t) dt`, ν > 0 |
| Caputo | 1967 | `D^α_C f(t) = 1/Γ(m-α) ∫_a^t f^(m)(τ)/(t-τ)^(α+1-m) dτ` |

La derivada de Riemann-Liouville es la derivada de orden entero de esa
integral de Cauchy: `D^α_RL f = d^m/dx^m I^(m-α) f`, con `m-1 < α < m`.
Caputo era la fórmula mejor conservada de la imagen: se confirma sin
cambios, verificada en el Caso J.

## Números verificados

**Lacroix** — `D^0.5 x = 2·√x/√π`:
- en `x = 1`: `1.128379167`; en `x = 4`: `2.256758334`.
- `D^0.5 (x²/2)` en `x = 1`: `0.752252778`, igual que el Caso D.

**Liouville, exponenciales** — `D^0.5 e^x` en `x = 1` da `e = 2.718281828`;
`D^0.5 e^(2x)` en `x = 1` da `√2·e² = 10.449703348`.

**Liouville, potencias negativas** — con `a = 2`, en `x = 1`:
- ν = 1: `-2` (la derivada ordinaria de `x^-2`); ν = 2: `6`.
- ν = 0.5: `1.329340388·i`, imaginario puro. No hay curva real que
  graficar para órdenes fraccionarios: es la misma advertencia del
  Caso J, ahora medida con su valor exacto.

**Laurent** — para potencias coincide con Lacroix, así que su
verificación numérica es la misma. No se programa una integral de
contorno compleja como curva real: Laurent es la justificación, no
otra curva distinta.

**Cauchy, integral de `f(x) = x²/2`** — `I^ν f(x) = x^(2+ν)/Γ(3+ν)`:
- ν = 1 en `x = 2`: `4/3 = 1.333333333`; ν = 2: `2/3 = 0.666666667`;
  ν = 0.5: `1.702153730` (Caso I).
- Por Simpson directo, con ν = 1 y ν = 2, salen los mismos valores
  `1.333333333` y `0.666666667`. Con ν = 0.5 Simpson directo no sirve:
  el núcleo `(x-t)^-0.5` diverge en `t = x`, y ahí manda la fórmula
  analítica.

**Seno, leyenda corregida** — `D^α sin(x)` por serie RL, límite 0:
- En `x = 0`: α = 0 da `0`, α = 0.5 da `0`, α = 1 da `1`. La curva que
  vale 1 es α = 1 (cos), no α = 0.
- En `x = π/2`: α = 0 da `1`, α = 0.5 da `0.619792030`, α = 1 da `0`.
  La curva que vale 1 es α = 0 (sin), no α = 1.
- En `x = 1`: α = 0.5 da `0.846056787`, igual que el Caso D.

**Fase vs RL en `x = 0`** — la fase `sin(α·π/2)` da `0.707106781`
con α = 0.5, mientras la RL da `0`. La diferencia es `0.707106781`.
En α = 1 ambas dan 1 y la diferencia es 0. La fase vale con límite
inferior -∞ (Liouville/Weyl), no con límite 0.

Control de la plantilla: la integral Simpson de `D^0.5 sin(x)` en
`[0, 2]` es `1.299927169`, contra el exacto `D^-0.5 sin(2) = 1.299950344`
del Caso I (diferencia `0.000023`, dentro de la tolerancia de Simpson).

## Límites

- La integral de Cauchy por Simpson directo solo se verifica con
  ν = 1 y ν = 2; con ν = 0.5 el núcleo es singular en el extremo.
- `D^ν x^(-a)` de Liouville con ν fraccionario es compleja; no se
  grafica como curva real.
- No se proyecta con ajuste lineal/cuadrático: una derivada
  fraccionaria no es una tendencia de datos.

## Archivos

- `src/tabla_historica_corregida.py` — `TABLA_CORREGIDA`,
  `lacroix_potencia`, `laurent_potencia`, `liouville_exponencial`,
  `liouville_potencia_negativa`, `cauchy_integral_x2_medio`,
  `cauchy_integral_simpson`, `seno_rl`, `seno_fase`,
  `diferencia_fase_rl_seno_cero`, `resumen_tabla_corregida`.
- `examples/tabla_historica_corregida.py` — la tabla corregida y la
  gráfica del seno en `[0, 10]`, el intervalo de la gráfica derecha
  de la lámina, con las etiquetas correctas.
- `tests/test_tabla_historica_corregida.py` — 9 tests nuevos.
- Salidas en `examples/salidas/`: `tabla_seno_corregido.csv` y
  `grafica_seno_corregido.svg`.

**138 tests en total, 9 nuevos del Caso L.**
