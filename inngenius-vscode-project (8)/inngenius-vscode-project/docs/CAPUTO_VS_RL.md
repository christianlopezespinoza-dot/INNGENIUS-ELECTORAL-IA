# Caso J — Caputo vs Riemann-Liouville: dónde difieren

## Qué faltaba

La lámina `02-derivada-fraccionaria-linedeltax.jpg`, Sección 2, anuncia
"Cinco Definiciones Correctas (100% Verificadas)": 1. Lacroix, 2. Liouville,
3. Riemann-Liouville, 4. Cauchy y 5. Caputo. Pero los casos D e I solo
usaron una fórmula, `D^α x^p = Γ(p+1)/Γ(p+1-α) · x^(p-α)`, que es la
misma para Riemann-Liouville y Caputo cuando `f(0) = 0` y `f'(0) = 0`,
que es el caso de `x²/2` y de `sin(x)`. Por eso la diferencia entre las
dos definiciones nunca se vio. Este caso la programa, con funciones
donde `f(0) = 1`.

## La fórmula

Para `0 < α < 1`, con límite inferior 0:

```
D^α_RL f(x) = D^α_C f(x) + f(0) · x^(-α) / Γ(1-α)
```

Caputo deriva primero y luego integra: la derivada de una constante
es 0, así que la constante desaparece. Riemann-Liouville integra
primero y luego deriva: la constante deja `x^(-α)/Γ(1-α)`.

## Números verificados

Con `f(x) = 1 + x²/2`, `α = 0.5`:

| x | Caputo D^0.5 f | RL D^0.5 f | Diferencia |
|---|---|---|---|
| 1 | 0.752252778 | 1.316442362 | 0.564189584 = 1/√π |
| 2 | 2.127692162 | 2.526634443 | 0.398942280 |

Con `g(x) = 1 + sin(x)`, `α = 0.5`, en `x = 1`:

- Caputo: `0.846056787` (igual que el Caso D, la constante no aporta)
- RL: `1.410246370`
- Diferencia: `0.564189584 = 1/√π`, la misma que con `f`, porque la
  diferencia solo depende de `f(0) = 1`, no del resto de la función.

Controles: en `α = 0` ambas dan `f(2) = 3`; en `α = 1` ambas dan
`f'(2) = 2`. La diferencia solo existe para órdenes fraccionarios.

- Integral Simpson de Caputo `D^0.5 f` en `[0, 2]` = `1.702153730`,
  igual que en el Caso D, porque la constante no aporta a Caputo.
- Integral analítica de RL `D^0.5 f` en `[0, 2]` = `3.297922851`
  = `1.702153730` + `2·√2/√π` = `1.702153730 + 1.595769121`.

## Las 5 definiciones, verificadas

1. **Lacroix** (derivada entera): cubierta por los controles `α = 1, 2`.
2. **Liouville** (potencias negativas): **no se programa como curva**.
   La fórmula de la lámina para `D^α x^(-2)` no se puede aplicar con la
   regla de Γ directa: `Γ(-2+1) = Γ(-1)` es un polo, y la integral
   `∫₀ˣ (x-τ)^... · τ^(-2) dτ` diverge en `τ = 0`. Con límite inferior
   0, `D^α x^(-2)` no existe como integral ordinaria. Queda como
   advertencia, no como número.
3. **Riemann-Liouville**: programada en los casos D e I y aquí.
4. **Cauchy** (integral fraccionaria, `ν < 0`): programada en el Caso I.
5. **Caputo**: programada aquí; coincide con RL si `f(0) = 0` y difiere
   en `f(0)·x^(-α)/Γ(1-α)` si no.

## Límites

- RL de una constante diverge en `x = 0` (término `x^(-α)`): la tabla
  y la gráfica empiezan en `x = 0.05`, no en 0.
- RL de `1 + x²/2` solo se programa para `α` en `[0, 1]`; Caputo de
  `x²/2` para `α` en `[0, 2]`.
- No se proyecta con ajuste lineal/cuadrático: una derivada
  fraccionaria no es una tendencia de datos.

## Archivos

- `src/caputo_vs_rl.py` — `caputo_x2_medio`, `rl_constante`,
  `caputo_uno_mas_x2_medio`, `rl_uno_mas_x2_medio`,
  `diferencia_rl_caputo`, `rl_seno_mas_uno`, `caputo_seno_mas_uno`,
  `resumen_caputo_vs_rl`.
- `examples/caputo_vs_rl.py` — las 3 curvas (Caputo, RL, diferencia)
  en `[0.05, 2]`.
- `tests/test_caputo_vs_rl.py` — 9 tests nuevos.
- Salidas en `examples/salidas/`: `tabla_caputo_vs_rl.csv` y
  `grafica_caputo_vs_rl.svg`.

**120 tests en total, 9 nuevos del Caso J.**
