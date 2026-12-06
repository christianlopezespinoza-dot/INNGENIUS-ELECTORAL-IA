# Regresión INNGENIUS — fórmula propia

## La fórmula

Regresión INNGENIUS α-Fibonacci (RIA), v1, α estándar = 0.5:

```
R  = x_max - x_min            (alcance)
u  = (x - x_min) / R          (x normalizado a [0, 1])
ŷ(u) = a + b·u + c · u^α / Γ(1 + α)
```

Coeficientes a, b, c por mínimos cuadrados ponderados, con pesos
Fibonacci truncados en 13 (ver abajo). Implementación:
`src/regresion_inngenius.py`, ejemplo `examples/regresion_inngenius.py`,
tests `tests/test_regresion_inngenius.py`.

## Por qué no es un clon

| Método | Base | Qué captura |
|---|---|---|
| Lineal | [1, x] | crecimiento constante |
| Cuadrática | [1, x, x²] | crecimiento que se acelera |
| **INNGENIUS** | **[1, u, u^0.5 / Γ(1.5)]** | **crecimiento rápido al inicio, luego lento** |

El término fraccionario viene del Caso D (derivada fraccionaria,
`D^α x^p = Γ(p+1)/Γ(p+1-α) · x^(p-α)`). No es `x²`, no es `log(x)`,
no es exponencial. En datos nacidos de `u^0.5`, la cuadrática no
recupera el modelo y la INNGENIUS sí (R² = 1, ver test
`test_no_es_cuadratica_en_datos_fraccionarios`).

## Pesos Fibonacci

Datos ordenados por x. Peso del i-ésimo dato:

```
w_i = min(F_{i+1}, 13),  F = 1, 1, 2, 3, 5, 8, 13, 21, ...
```

El tope en 13 es el límite Fibonacci del proyecto (N < 13).
Sin tope, F crece exponencial y el último dato dominaría el ajuste.
Con tope, los datos recientes pesan más, pero ninguno domina.

## Pruebas de alcance de datos (obligatorias)

Toda regresión INNGENIUS se entrega con estas 3 pruebas, no solo con R²:

1. **Alcance:** R, densidad n/R, n. Si R = 0 o n < 5, no hay regresión.
2. **Hold-out por rango:** se entrena con u ≤ 0.7 y se prueba con
   u > 0.7. Se reporta MAE/RMSE de prueba y el cociente
   `RMSE_prueba / RMSE_entrenamiento`. Si > 3, veredicto
   **NO ESTABLE fuera del alcance de entrenamiento**.
   No es un split al azar: es un split por rango, que es lo que
   importa al proyectar.
3. **Extrapolación acotada:** proyección a u = 1.10, 1.25 y 1.50
   (10%, 25%, 50% más allá de R). Se reporta la pendiente
   `dŷ/du = b + c·α·u^(α-1)/Γ(1+α)`. Con c > 0 y α < 1, la
   pendiente decrece al alejarse: el crecimiento está acotado.
   Nunca se proyecta más allá de 1.5·R sin advertirlo, y
   `predecir()` marca `fuera_de_alcance` con su distancia en % de R.

## Resultados verificados (ejemplo E2, curva de aprendizaje)

- E1: datos nacidos de la fórmula, recupera a=2, b=3, c=4 exactos,
  R² = 1.000000, MAE = 1.78e-15.
- E2: INNGENIUS R² = 0.9913, lineal R² = 0.8951: la fraccionaria
  explica mucho mejor el crecimiento que se frena.
  Fórmula ajustada: ŷ(u) = 2.8659 - 9.1084·u + 52.8349·u^0.5/Γ(1.5).
- E3, prueba de alcance en E2: entrena con el 70% inicial (n=7),
  prueba con el 30% final (n=2). RMSE entrena 0.826, RMSE prueba
  3.325, cociente 4.03 → **NO ESTABLE fuera del alcance de
  entrenamiento**, R² prueba = -1.76. La prueba funciona: con solo
  9 datos y 2 en prueba, no se puede confiar en la proyección
  sin más datos. Hay que conseguir más puntos en el último tramo
  antes de proyectar.
- Extrapolación acotada: la pendiente dŷ/du decrece de 19.31
  (+10%) a 17.55 (+25%) y 15.23 (+50%), como debe ser con c > 0.

## Límites

- n ≥ 5, R > 0, α en (0, 1].
- Es regresión descriptiva / de proyección acotada, no causal.
- Si los datos son de verdad lineales, la INNGENIUS los aproxima
  con R² > 0.99, pero la lineal es más simple: úsala entonces.
  La INNGENIUS es para curvas que arrancan rápido y se frenan.
