# Caso G — ML Kids: aprender ML jugando, Inngenius Kids 6-12

## Fuente

Mapa "El mapa completo para aprender ML jugando", edición
Inngenius Kids 6-12, compartido por Christian el 2026-12-02.
Resumen en `docs/MAPA_ML_KIDS.md`. Datos del mapa, sin inventar
nada más:

- 10 pasos: Training Data, Pattern, Prediction, Model, Accuracy,
  Epochs, Test, Improve, Play, Inngenius
- Training Data: [2, 4, 6, 8, 10, 12]
- Pattern: +2 cada vez
- Prediction: siguiente dato 14
- Accuracy: 92%
- Epochs: 12/20 vueltas de práctica

## Modelo

La secuencia es aritmética de diferencia 2. Con n el paso
(n = 0, 1, 2, ...), el término es:

- `f(n) = 2*n + 2`
- `f(0) = 2, f(1) = 4, f(2) = 6, f(3) = 8, f(4) = 10, f(5) = 12`
- `f(6) = 14`, la predicción del siguiente dato

Es el modelo del patrón, no una medición: el mapa solo da
6 datos y el patrón +2, no una curva de entrenamiento real.

## Números verificados

| n | f(n) |
|---|------|
| 0 | 2 |
| 1 | 4 |
| 2 | 6 |
| 3 | 8 |
| 4 | 10 |
| 5 | 12 |
| 6 | **14** (predicción) |

- Accuracy: **92% = 0.92**, tasa de error **0.08** (dato del mapa)
- Epochs: **12/20 = 0.6 = 60%** de práctica, faltan **8**
- Ajuste lineal de los 6 datos: **y = 2x + 2, R² = 1.0**,
  y proyecta f(6) = 14, igual que el modelo

Controles independientes, con la plantilla de microMathematics:

- Integral Simpson de `f(x) = 2x + 2` en `[0, 5]` = **35**,
  igual que la integral analítica `[x² + 2x]₀⁵ = 25 + 10`.
- Derivada numérica de `f` = **2** en cualquier x.

## Archivos

- `src/ml_kids.py` — `modelo()`, `termino()`, `secuencia()`,
  `siguiente_dato()`, `predecir()`, `accuracy_decimal()`,
  `tasa_error()`, `progreso_epochs()`, `epochs_restantes()`,
  `resumen_ml_kids()`.
- `examples/ml_kids.py` — el ejemplo paso a paso, con la
  plantilla de 5 pasos de microMathematics. Genera
  `examples/salidas/tabla_ml_kids.csv` y
  `grafica_ml_kids.svg`.
- `tests/test_ml_kids.py` — 9 tests con valores a mano,
  incluidos los dos controles independientes y el ajuste lineal.

## Límites

- El 92% es el dato del mapa; sin el conteo de aciertos y
  pruebas no se puede recomponer cuántos aciertos son
  (92 de 100 sería una suposición).
- Los 12/20 epochs son vueltas de práctica del mapa, no
  épocas de un entrenamiento real con pérdida medida.
- No se proyecta más allá del siguiente dato sin más datos:
  f(6) = 14 es la predicción del patrón, no una garantía.
- El ejemplo anterior de `examples/ml_kids.py` tenía
  `modelo(x) = x + 2`, que no reproduce la secuencia
  (da 4 para el primer dato, no 2); se corrigió a
  `f(n) = 2*n + 2` en `src/ml_kids.py`.
