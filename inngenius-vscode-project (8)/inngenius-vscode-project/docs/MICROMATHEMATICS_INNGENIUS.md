# Caso M — microMathematics INNGENIUS, la versión completa

Fuente: microMathematics Plus v2.23.3, Mikhail Kulesh, manual en
español (12 págs.), `docs/microMathematics-v2.23.3-es.pdf`.
El PDF que Christian volvió a compartir el 2026-12-06 es el mismo
que ya estaba guardado (hash SHA-256 `11d316aa…974` en ambos), así
que no se duplicó: esta es la versión INNGENIUS del manual completo,
no otra copia del PDF.

Lo que ya existía era solo la plantilla de 5 pasos
(`src/graficas_micromathematics.py`, `docs/HOJA_TRABAJO_-
MICROMATHEMATICS.md`): intervalo, función, tabla, análisis y
proyección. Este caso programa el resto del manual, sección por
sección, como una hoja de trabajo en Python.

## Mapa sección por sección

| Manual | En INNGENIUS (`src/micromathematics_inngenius.py`) |
|---|---|
| §1.2.1 Constante | `PI`, `E`, `numero_complejo(5, 3)` = 5 + 3i |
| §1.2.2 Unidades | `angulo_dms`, `convertir`, `Cantidad` |
| §1.2.3 Intervalo | `intervalo` (reutilizado de la plantilla) |
| §1.2.4 Función | `Hoja.definir_funcion`, funciones de 1 y 2 args |
| §1.2.5 Matriz | `Matriz1D`, `Matriz2D`, `matriz_r_manual`, `matriz_manual_m` |
| §1.3 Vista de resultados | `vista_resultados`, `resumen_vector` (primeros 6 + último) |
| §1.4 Gráfico de funciones | §2: `f_grafica`, `g_grafica`, `h_grafica` |
| §1.5 Gráfica 3D | §4: `funcion_3d_f`, `funcion_3d_r`, `superficie_matrices`, `graficar_mapa_calor_svg` |
| §1.6 Texto / §1.7 Imagen | `Hoja.agregar_texto`, `Hoja.agregar_imagen` (ruta + tamaño) |
| §2 Ejemplo gráfica | f, g, h en [−30, 30], N = 300 |
| §3 Polar | `polar_a_cartesiano`, `curva_polar`, caracol y arce japonés |
| §5.1 Taylor | `taylor_cos`, `error_taylor_cos` (reutilizados) |
| §5.2 Binomios | `serie_binomio`, `binomio_exacta` |
| §5.3 Integrales | `integral_manual`, `integral_manual_exacta`, `integral_manual_simpson` |
| §6.2 Icono | `s_icono`, `r_icono`, `punto_icono` |

## Las fórmulas

- **Complejo:** `|5 + 3i| = 5.830951895`, Re = 5, Im = 3.
- **Ángulo:** `45° + 30' + 15" = 45.504166667°`.
- **Unidades:** `10 km/hr = 2.777777778 m/s`; `10 m = 1000 cm`.
  Convertir entre magnitudes distintas (m a s) da `ValueError`.
- **Matriz §1.2.5:** `M(k, m) = sin(k/10)² − 3·|cos(m/10)|`,
  k en [0, 100], m en [0, 200]. Lo no asignado es 0; fuera de
  rango, negativo o complejo es NaN, como en el manual.
- **Vista §1.3:** un número si no hay intervalo; un vector si lo
  hay, del que se muestran los primeros 6 y el último.
- **§2:** `f(x) = 25 + 10·sin(√|x|)`, `g(x) = e^{|x|/15}`,
  `h(x) = min(f(x), g(x))`. En [−30, 30], h = g, porque g < f ahí.
- **Caracol §3.1:** A = 1.1, B = 1.271, q = 2;
  `r1(f) = A + 2·sin(B·f)^q`, `r2(f) = A + 2·sin(B·f + r1(f))^q`,
  `r(f) = r2(f)·floor(f)/10`.
- **Arce §3.2:** `s1(f) = (1 + sin f)·(1 − 0.9·|sin(4f)|)`,
  `s2(f) = 0.9 + 0.05·cos(200f)`,
  `r(f) = floor(f)·s1(f)·s2(f) + random(2) − 1`.
- **Icono §6.2:** `s(f) = 4 + sin(5f) + sin(10·f²) + sin(60·f⁶)`,
  `r(f) = 0.9·(1 + f/50)·s(f)`, `x = r·cos f`, `y = r·sin f`.
- **3D §4, lectura INNGENIUS** (el PDF pierde los superíndices al
  extraer el texto, así que queda escrita aquí):
  `F(x, y) = sin(3·x²)·cos(y²)`, `R(x, y) = sin(5·x²·(y − x))`.
  Superficie por matrices: `xn = (x1 + (x2−x1)·n/N)²`,
  `rn,m = 0.04·xn + 0.02·ym`,
  `tn,m = (xn + 0.05·ym)·exp(1 − rn,m)`,
  `Fn,m = sin(xn + 0.1·ym)/(0.15 + rn,m) + tn,m/10`.
- **Binomio §5.2:** `Tf(x, α, N) = Σ Π (α−k+1)/k · xⁿ`,
  contra `f(x, α) = (1 + x)^α`.
- **Integral §5.3, lectura INNGENIUS:**
  `∫₀^{3π/2} 2·cos(2x/9) dx = 9·sin(π/3) = 9·√3/2 = 7.794228634`.
  Es la reconstrucción que cuadra con los tres números del manual:
  el valor 7.79423, la analítica `9·√3/2` y el error Simpson
  del orden de 1e-9.

## Números verificados

- `|5 + 3i| = 5.830951895`; `45°30'15" = 45.504166667°`.
- `M(5, 10) = -1.39106`, `M(10, 5) = -1.92467` (exactos del manual);
  `M(10i, 100) = NaN`, `M(90, 210) = NaN`.
- Matriz r: `[5.0, 0.0, -4.0, 6.0]`.
- §2: `f(0) = 25`, `g(0) = 1`, `h(0) = 1`;
  `f(30) = 17.785045`, `g(30) = 7.389056`;
  f: min 15.000, max 34.998; g: min 1.000, max 7.389.
- Caracol: `r1(0) = 1.1`, `r2(0) = 2.688501`, `r(1) = 0.261341`,
  `r(10) = 2.940613`.
- Arce: `s1(0) = 1`, `s2(0) = 0.95`, `r(1, ruido 0) = 0.542788`.
- Icono: `s(0) = 4`, `r(0) = 3.6`, punto en f = 0: `(3.6, 0)`;
  `s(1) = 2.192244`, `r(1) = 2.012480`.
- 3D: `F(0, 0) = 0`, `F(1, 0) = sin(3) = 0.141120008`,
  `F(0, 1) = 0`, `R(1, 1) = 0`, `R(1, 2) = -0.958924`;
  superficie centro (n = m = 50): `F = 0` exacto.
- Binomio: `(1 + 3)²` con N = 2 da `16` exacto;
  `(1 + 0.25)^0.5` con N = 10 da `1.118033987` contra
  `√1.25 = 1.118033989`.
- Integral: Simpson (301 puntos) `7.794228634`, error `6.43e-12`
  contra la exacta; el manual reporta `4.26681E-9` con sus cifras
  significativas, mismo orden de magnitud.
- Taylor (reutilizado): `cos(1)` con N = 5 da `0.540302304`,
  error `2.08e-09`.

## La hoja, en código

```python
hoja = Hoja()
hoja.definir_constante("N", 300)
hoja.definir_constante("v", 10, "km/hr")   # .a("m/s") -> 2.7778
hoja.definir_intervalo("x", 0, 10, 101)
hoja.definir_funcion("f", lambda x: x**2)
hoja.calcular("f", "x")  # primeros 6 + último, como en §1.3
```

## Límites, de frente

- No es la app de Android: no hay edición táctil, deshacer,
  exportar a LaTeX ni imagen desde la app. Es la hoja de trabajo
  en Python, con los mismos objetos y las mismas fórmulas.
- La gráfica 3D no es interactiva con rotación: sale como mapa
  de calor SVG (`mapa_3d.svg`), con la misma paleta INNGENIUS.
- El `random(2)` del arce no es reproducible por sí solo: en
  `r_arce` el ruido se pasa como argumento (0 por defecto) y el
  ejemplo lo genera con semilla fija (7).
- Las dos fórmulas del §4 y el integrando del §5.3 son lecturas
  INNGENIUS del PDF (los superíndices se pierden al extraer el
  texto): quedan escritas explícitamente arriba, con los números
  del manual que las confirman.
- No se proyecta con ajuste lineal/cuadrático: ni las polares,
  ni la 3D, ni la integral son tendencias de datos.

## Archivos

- `src/micromathematics_inngenius.py` — `Hoja`, `Cantidad`,
  `Matriz1D`, `Matriz2D`, constantes, unidades, §2, §3, §4, §5.2,
  §5.3, §6.2, `resumen_caso_m`.
- `examples/micromathematics_inngenius.py` — las seis secciones
  del manual, en orden, con sus salidas.
- `tests/test_micromathematics_inngenius.py` — 9 tests nuevos.
- `examples/crear_pdf_micromathematics.py` — genera este manual
  como PDF: `docs/MICROMATHEMATICS_INNGENIUS.pdf`, 7 páginas A4
  (portada, §1, §2, §3, §4, §5, §6.2 y cierre), con las gráficas
  y las tablas de control. Necesita matplotlib, que no está en
  `requirements.txt`: `pip install matplotlib`, o el Python del
  sistema en Kali. Se corre con
  `python3 examples/crear_pdf_micromathematics.py`.
  Los números y las gráficas del PDF salen del código del Caso M,
  no se escriben a mano. Las 7 páginas se revisaron en imagen:
  portada, hoja, §2, polar, 3D, series e icono, sin solapamientos.
- Salidas en `examples/salidas/`: `tabla_funcion_micro.csv`,
  `grafica_funcion_micro.svg`, `tabla_caracol.csv`,
  `grafica_caracol.svg`, `tabla_arce.csv`, `grafica_arce.svg`,
  `tabla_binomio.csv`, `grafica_binomio.svg`, `tabla_icono.csv`,
  `grafica_icono.svg`, `mapa_3d.svg`.

**147 tests en total, 9 nuevos del Caso M.**
