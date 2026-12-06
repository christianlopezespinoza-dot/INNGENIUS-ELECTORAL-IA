# Diferenciales de orden superior

## Fuente

Página escaneada que compartió Christian el 2026-12-02, con el texto
revuelto por el OCR. Se limpió en el chat antes de programarla.

Dos correcciones del escaneo, dichas en claro:

- Donde el texto ponía `d²y = f'(x) d²x`, va **`f''(x)`**, no `f'(x)`.
  La segunda diferencial es la diferencial de la primera.
- Donde ponía `dy = f'lx) dx`, va `dy = f'(x) dx`.

La segunda parte de la página pegada ya no es cálculo: es de
colecciones de Java (ArrayList, HashMap, TreeSet, etc.), así que
no se mezcla con las diferenciales y no se programa aquí.

## La idea, con dx fijo

- `dy = f'(x) dx`
- `d²y = f''(x) dx²`
- `d³y = f'''(x) dx³`
- `dⁿy = f⁽ⁿ⁾(x) dxⁿ`

## Ejemplo verificado

`y = 4x⁵ - 5x² - 1`

- `y' = 20x⁴ - 10x` → `dy = (20x⁴ - 10x) dx`
- `y'' = 80x³ - 10` → `d²y = (80x³ - 10) dx²`
- `y''' = 240x²` → **`d³y = 240x² dx³`**

Con `dx = 1`:

| x | y | dy | d²y | d³y |
|---|---|----|-----|-----|
| 1 | -2 | 10 | 70 | 240 |
| 2 | 107 | 300 | 630 | 960 |

Con `dx = 0.1` en `x = 1`, la diferencial escala con `dxⁿ`:
`dy = 1.0`, `d²y = 0.70`, `d³y = 0.24`.

Control independiente: la integral de `f'''` en `[0, 2]` es
`f''(2) - f''(0) = 630 - (-10) = 640`, y Simpson da lo mismo.

## Archivos

- `src/diferenciales.py` — `derivar_polinomio()`, `evaluar_polinomio()`,
  `derivada_en()`, `diferencial()`, `diferenciales_ejemplo()`,
  `polinomio_a_texto()`. El polinomio se guarda como coeficientes
  en orden ascendente: `[-1, 0, -5, 0, 0, 4]`.
- `examples/diferenciales.py` — el ejemplo paso a paso, con la
  plantilla de 5 pasos de microMathematics. Genera
  `examples/salidas/tabla_diferenciales.csv` y
  `grafica_diferenciales.svg`.
- `tests/test_diferenciales.py` — 10 tests con valores a mano,
  incluido el control numérico de `f''` en `x = 1`.

## Límites

- Solo polinomios, con `dx` fijo. Si `dx` varía, la fórmula
  `dⁿy = f⁽ⁿ⁾(x) dxⁿ` ya no vale tal cual.
- Derivar más allá del grado da 0, como debe ser.
