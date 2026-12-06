# Hoja de trabajo estándar — microMathematics + INNGENIUS

Fuente: microMathematics Plus v2.23.3, Mikhail Kulesh, manual en español (12 págs.).
Archivo original: `microMathematics-v2.23.3-es.pdf` (lo compartió Christian el 2026-12-02).

## La plantilla: 5 pasos, siempre igual

Toda gráfica en INNGENIUS, en la app o en Python, sigue estos 5 pasos.
No se salta ninguno, no se cambia el orden.

| Paso | En microMathematics | En Python (`src/graficas_micromathematics.py`) |
|---|---|---|
| 1. Intervalo | `x := [x1, x1 + (x2-x1)/N .. x2]` (§1.2.3) | `intervalo(x1, x2, N)` |
| 2. Función | `f(x) := ...` (§1.2.4) | una función `lambda x: ...` o `def` |
| 3. Tabla | Vista de resultados `□ = □` (§1.3) | `tabla(f, xs)` + `exportar_csv()` |
| 4. Análisis | Resultado numérico, derivada, integral | `analizar()`, `derivada_numerica()`, `integral_simpson()` |
| 5. Proyección | — (se hace con la tabla) | `ajuste_lineal()`, `ajuste_cuadratico()`, `mejor_ajuste()` |

## Cómo replicarlo en la app de microMathematics

1. **Nuevo elemento > Añadir ecuación.** Escribe las constantes:
   ```
   N := 300
   x1 := 0
   x2 := 2
   ```
2. **Intervalo.** En otra ecuación, pon a la izquierda `x` y a la derecha el
   intervalo equidistante (§1.2.3):
   ```
   x := [x1, x1 + (x2 - x1)/N .. x2]
   ```
3. **Función.** Otra ecuación, por ejemplo:
   ```
   f(x) := x^2
   ```
4. **Vista de resultados.** Nuevo elemento > Añadir vista de resultados,
   pon `f(x)` a la izquierda y pulsa **Calcular** (§1.3). Solo se ven los
   primeros 6 y los últimos valores; el resto está en **Detalles**.
5. **Gráfico.** Nuevo elemento > Añadir gráfico de funciones (§1.4):
   función en el campo medio-izquierdo, argumento `x` en el campo
   medio-inferior. Los otros 4 campos son los límites; si quedan vacíos,
   la app los calcula sola.
6. **Integral.** En una vista de resultados pon la integral definida y
   compárala con la solución analítica (§5.3). Ejemplo del manual:
   la integral da 7.79423 y el error numérico 4.26681E-9.

## Reglas de análisis

- **Integral:** siempre por Simpson, con N par de intervalos si es posible.
  Verificación: ∫₀² x² dx = 8/3 = 2.6667. Si Simpson no da eso, el intervalo está mal.
- **Derivada:** diferencia central, h = 1e-5. Verificación: f(x)=x², f'(2)=4.
- **Taylor:** solo cerca del punto de expansión. cos(x) con N=5 es bueno
  cerca de 0 y se degrada hacia 2π. Siempre reporta el error Δ(x, N) (§5.1).
- **Proyección:** reporta siempre R² y la fórmula. Si el cuadrático no mejora
  el R² del lineal, quédate con el lineal. Nunca proyectes más allá del doble
  del rango de datos sin decirlo.

## Reglas de gráfica

- Título con la función y el intervalo, por ejemplo `f(x) = x^2 en [0, 2]`.
- Ejes con cuadrícula, etiquetas en x e y, leyenda con el nombre de cada serie.
- Colores estándar, en orden: azul #2563eb, rosa #db2777, verde #059669,
  naranja #d97706, morado #7c3aed. Proyección: cian #0ea5e9, punteada.
- Exporta siempre la tabla CSV junto con la gráfica. Una gráfica sin tabla
  no es estándar.

## Caso D — Derivada fraccionaria (lámina de LiNeΔX)

Fuente: `assets/imagenes/02-derivada-fraccionaria-linedeltax.jpg`.
Ejemplo de la lámina: `f(x) = x²/2`, con las 5 definiciones
(Lacroix, Liouville, Riemann-Liouville, Cauchy y Caputo) y `D^α sin(x)`.

- Fórmula para potencias: `D^α x^p = Γ(p+1)/Γ(p+1-α) · x^(p-α)`.
  Para `f(x) = x²/2`: `D^α f(x) = x^(2-α) / Γ(3-α)`.
- Controles, estilo Fuenlabrada: `α=0` recupera `f`, `α=1` da `f'(x)=x`,
  `α=2` da `f''(x)=1`. Con `α=0.5`: `D^0.5 f(1) = 0.752253` y
  `D^0.5 f(2) = 2.127692`.
- Para `sin(x)`, serie término a término:
  `D^α sin(x) = Σ (-1)^n · x^(2n+1-α) / Γ(2n+2-α)`.
  Controles: `α=0` da `sin(x)`, `α=1` da `cos(x)`;
  `D^0.5 sin(1) = 0.846057`, entre `sin(1)` y `cos(1)`.
- No se proyecta con ajuste lineal/cuadrático: una derivada
  fraccionaria no es una tendencia de datos.
- Código: `examples/derivada_fraccionaria.py`, funciones en
  `src/graficas_micromathematics.py`, tests en
  `tests/test_derivada_fraccionaria.py` (7 tests).

## Caso E — NEON GT CONCEPT (imagen 03)

Fuente: `assets/imagenes/03-neon-gt-concept.jpg`.
Datos de la imagen: ~1200 HP, 0-100 km/h en 1.8 s,
4620 × 2100 × 1080 mm.

- Modelo de aceleración constante (la media 0-100):
  `v(t) = a·t`, `s(t) = (1/2)·a·t²`, con
  `a = 27.777778 / 1.8 = 15.432099 m/s² = 1.5731 g`.
- Controles: integral Simpson de `v(t)` en `[0, 1.8]` = **25.0 m**
  (la distancia 0-100), y derivada numérica de `v(t)` = `a`.
- No se proyecta con ajuste lineal/cuadrático: `v(t)` ya es
  una recta por modelo, no datos.
- Límite: sin la masa en la imagen no hay fuerza ni energía
  cinética; la potencia es aproximada (“~1200 HP”).
- Código: `src/neon_gt.py`, `examples/neon_gt.py`,
  `tests/test_neon_gt.py` (9 tests), `docs/NEON_GT.md`.

## Archivos

- `src/graficas_micromathematics.py` — la plantilla en código.
- `examples/graficas_estandar.py` — 3 casos que la usan (x², cos vs Taylor, datos + proyección).
- `examples/derivada_fraccionaria.py` — caso D, derivada fraccionaria de `x²/2` y de `sin(x)`.
- `tests/test_graficas.py` — 9 tests con valores verificados a mano.
- `tests/test_derivada_fraccionaria.py` — 7 tests con valores verificados a mano.
- Salidas del ejemplo: `examples/salidas/*.svg` y `*.csv`.
