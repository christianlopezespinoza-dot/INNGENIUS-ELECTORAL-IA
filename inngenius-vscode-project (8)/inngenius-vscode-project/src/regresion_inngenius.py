"""Regresión INNGENIUS — fórmula propia, no un clon de lineal/cuadrática.

Nombre: Regresión INNGENIUS α-Fibonacci (RIA).

Fórmula (v1, estándar INNGENIUS, α = 0.5):

    u = (x - x_min) / R,   R = x_max - x_min  (alcance)
    ŷ(u) = a + b·u + c · u^α / Γ(1 + α)

Por qué no es lineal ni cuadrática:
  * Lineal usa [1, x]. Cuadrática usa [1, x, x²].
  * Esta usa [1, u, u^α / Γ(1+α)] con α = 0.5: un término fraccionario
    cóncavo, heredado del Caso D (derivada fraccionaria, D^α x^p).
    Captura crecimiento rápido al inicio y luego más lento, como una
    curva de aprendizaje. No es x², no es log(x), no es exponencial.
  * Los coeficientes a, b, c se resuelven por mínimos cuadrados
    PONDERADOS, no ordinarios.

Pesos Fibonacci (ADN Panchito, N < 13):
  * Datos ordenados por x. Peso del i-ésimo dato (i = 0..n-1):
        w_i = min(F_{i+1}, 13)
    con F = 1, 1, 2, 3, 5, 8, 13, 21, ...
    El tope en 13 es el mismo límite del Fibonacci del proyecto
    (N < 13): sin tope, F crece exponencial y el último dato
    dominaría todo el ajuste. Con tope, los datos recientes
    pesan más, pero ninguno domina.
  * w se normaliza a suma 1 solo para reportar; el ajuste usa w.

Pruebas de alcance (obligatorias, no opcionales):
  1. Alcance R, densidad n/R y cobertura.
  2. Hold-out por rango: se entrena con u <= 0.7 y se prueba
     con u > 0.7. Se reporta MAE/RMSE de prueba y el cociente
     error_prueba / error_entrenamiento. Si > 3, el modelo
     NO es estable fuera de su alcance de entrenamiento.
  3. Extrapolación acotada: se proyecta a u = 1.10, 1.25 y 1.50
     (10%, 25% y 50% más allá de R). Se reporta la derivada
     dŷ/du = b + c·α·u^(α-1)/Γ(1+α): con c > 0 y α < 1, la
     pendiente DECRECE al alejarse, el crecimiento está acotado.
     Nunca se proyecta más allá de 1.5·R sin advertirlo.

Límites:
  * n >= 5 y R > 0. Si no, no hay regresión.
  * α debe estar en (0, 1]. α = 0.5 es el estándar INNGENIUS.
  * Esto es una regresión descriptiva / de proyección acotada,
    no una prueba causal.
"""
from __future__ import annotations

import math

import numpy as np

ALPHA_ESTANDAR = 0.5
TOPE_FIBONACCI = 13


def fibonacci_pesos(n: int) -> np.ndarray:
    """Pesos Fibonacci truncados en 13, para n datos ordenados por x.

    F: 1, 1, 2, 3, 5, 8, 13, 13, 13, ...
    """
    if n < 1:
        raise ValueError("n debe ser >= 1")
    fib = [1, 1]
    while len(fib) < n:
        fib.append(fib[-1] + fib[-2])
    pesos = np.array([min(f, TOPE_FIBONACCI) for f in fib[:n]], dtype=float)
    return pesos


def _diseno(u: np.ndarray, alpha: float) -> np.ndarray:
    """Matriz de diseño [1, u, u^alpha / Gamma(1+alpha)]."""
    u = np.asarray(u, dtype=float)
    frac = np.power(u, alpha, where=u > 0, out=np.zeros_like(u)) / math.gamma(1 + alpha)
    return np.column_stack([np.ones_like(u), u, frac])


def _metricas(y_real: np.ndarray, y_pred: np.ndarray) -> dict:
    err = np.asarray(y_real, dtype=float) - np.asarray(y_pred, dtype=float)
    mae = float(np.mean(np.abs(err)))
    rmse = float(np.sqrt(np.mean(err**2)))
    ss_res = float(np.sum(err**2))
    ss_tot = float(np.sum((y_real - np.mean(y_real)) ** 2))
    r2 = 1.0 - ss_res / ss_tot if ss_tot > 0 else (1.0 if ss_res == 0 else 0.0)
    return {"mae": mae, "rmse": rmse, "r2": r2}


def regresion_inngenius(xs, ys, alpha: float = ALPHA_ESTANDAR, pesos_fibonacci: bool = True) -> dict:
    """Ajusta ŷ(u) = a + b·u + c·u^α/Γ(1+α), con u = (x-x_min)/R.

    Devuelve un dict-modelo con coeficientes, métricas y una función
    `predecir(x_nuevo)` que marca si x está fuera de alcance.
    """
    xs = np.asarray(xs, dtype=float)
    ys = np.asarray(ys, dtype=float)
    if len(xs) != len(ys):
        raise ValueError("xs e ys deben tener la misma longitud")
    if len(xs) < 5:
        raise ValueError("La regresión INNGENIUS necesita al menos 5 datos")
    if not 0 < alpha <= 1:
        raise ValueError("alpha debe estar en (0, 1]")
    orden = np.argsort(xs)
    xs, ys = xs[orden], ys[orden]
    x_min, x_max = float(xs[0]), float(xs[-1])
    alcance = x_max - x_min
    if alcance <= 0:
        raise ValueError("El alcance R = x_max - x_min debe ser > 0")

    u = (xs - x_min) / alcance
    pesos = fibonacci_pesos(len(xs)) if pesos_fibonacci else np.ones(len(xs))
    X = _diseno(u, alpha)
    # Mínimos cuadrados ponderados: sqrt(w) * X, sqrt(w) * y
    sw = np.sqrt(pesos)
    coef, *_ = np.linalg.lstsq(X * sw[:, None], ys * sw, rcond=None)
    a, b, c = (float(v) for v in coef)
    y_pred = X @ coef
    met = _metricas(ys, y_pred)

    def predecir(x_nuevo):
        x_nuevo = np.asarray(x_nuevo, dtype=float)
        u_nuevo = (x_nuevo - x_min) / alcance
        frac = np.power(u_nuevo, alpha, where=u_nuevo > 0, out=np.zeros_like(u_nuevo, dtype=float)) / math.gamma(1 + alpha)
        y_hat = a + b * u_nuevo + c * frac
        fuera = (x_nuevo < x_min) | (x_nuevo > x_max)
        distancia = np.where(
            x_nuevo > x_max, (x_nuevo - x_max) / alcance,
            np.where(x_nuevo < x_min, (x_min - x_nuevo) / alcance, 0.0),
        )
        return {
            "y": y_hat if y_hat.shape else float(y_hat),
            "u": u_nuevo,
            "fuera_de_alcance": bool(fuera) if fuera.shape == () else fuera,
            "distancia_alcance": distancia if distancia.shape else float(distancia),
        }

    return {
        "metodo": "Regresión INNGENIUS α-Fibonacci",
        "alpha": float(alpha),
        "a": a,
        "b": b,
        "c": c,
        "formula": f"ŷ(u) = {a:.4f} + {b:.4f}·u + {c:.4f}·u^{alpha}/Γ({1 + alpha})",
        "x_min": x_min,
        "x_max": x_max,
        "alcance": alcance,
        "densidad": len(xs) / alcance,
        "n": len(xs),
        "pesos_fibonacci": pesos_fibonacci,
        "pesos": pesos / pesos.sum(),
        "r2": met["r2"],
        "mae": met["mae"],
        "rmse": met["rmse"],
        "predecir": predecir,
    }


def prueba_alcance(xs, ys, alpha: float = ALPHA_ESTANDAR, fraccion_entrenamiento: float = 0.7) -> dict:
    """Hold-out POR RANGO, no al azar: entrena con el 70% inicial del alcance.

    Si el error de prueba es > 3x el de entrenamiento, el modelo no es
    estable fuera de su alcance. Devuelve el dict con el veredicto.
    """
    xs = np.asarray(xs, dtype=float)
    ys = np.asarray(ys, dtype=float)
    orden = np.argsort(xs)
    xs, ys = xs[orden], ys[orden]
    if len(xs) < 5:
        raise ValueError("Se necesitan al menos 5 datos para la prueba de alcance")
    x_min, x_max = float(xs[0]), float(xs[-1])
    corte = x_min + fraccion_entrenamiento * (x_max - x_min)
    tr = xs <= corte
    te = ~tr
    if tr.sum() < 5 or te.sum() < 1:
        raise ValueError("El corte deja muy pocos datos en entrenamiento o en prueba")
    modelo = regresion_inngenius(xs[tr], ys[tr], alpha=alpha)
    y_tr = np.array([modelo["predecir"](float(x))["y"] for x in xs[tr]])
    y_te = np.array([modelo["predecir"](float(x))["y"] for x in xs[te]])
    met_tr = _metricas(ys[tr], y_tr)
    met_te = _metricas(ys[te], y_te)
    cociente = met_te["rmse"] / met_tr["rmse"] if met_tr["rmse"] > 0 else (0.0 if met_te["rmse"] == 0 else float("inf"))
    return {
        "corte_x": float(corte),
        "n_entrenamiento": int(tr.sum()),
        "n_prueba": int(te.sum()),
        "mae_entrenamiento": met_tr["mae"],
        "rmse_entrenamiento": met_tr["rmse"],
        "mae_prueba": met_te["mae"],
        "rmse_prueba": met_te["rmse"],
        "r2_prueba": met_te["r2"],
        "cociente_rmse": float(cociente),
        "estable": bool(cociente <= 3.0),
        "veredicto": "ESTABLE en alcance" if cociente <= 3.0 else "NO ESTABLE fuera del alcance de entrenamiento",
        "modelo_entrenamiento": modelo,
    }


def prueba_extrapolacion(modelo: dict, factores=(0.10, 0.25, 0.50)) -> list[dict]:
    """Proyección acotada a 10%, 25% y 50% más allá del alcance.

    Reporta la pendiente dŷ/du en cada punto: con c > 0 y α < 1,
    debe decrecer al alejarse.
    """
    alpha = modelo["alpha"]
    a, b, c = modelo["a"], modelo["b"], modelo["c"]
    gamma = math.gamma(1 + alpha)
    out = []
    for f in factores:
        u = 1.0 + f
        x = modelo["x_min"] + u * modelo["alcance"]
        y = a + b * u + c * (u**alpha) / gamma
        # Derivada: b + c·α·u^(α-1)/Γ(1+α). En u=1 es la pendiente al borde.
        deriv = b + c * alpha * (u ** (alpha - 1)) / gamma if u > 0 else b
        out.append({
            "factor": float(f),
            "u": float(u),
            "x": float(x),
            "y_predicho": float(y),
            "pendiente_du": float(deriv),
        })
    return out
