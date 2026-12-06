"""Caso G — ML Kids: aprender ML jugando, Inngenius Kids 6-12.

Fuente: mapa 'El mapa completo para aprender ML jugando',
edición Inngenius Kids 6-12 (compartido por Christian el
2026-12-02). Resumen en docs/MAPA_ML_KIDS.md. Datos del mapa,
sin inventar nada más:
  - 10 pasos: Training Data, Pattern, Prediction, Model,
    Accuracy, Epochs, Test, Improve, Play, Inngenius
  - Training Data: [2, 4, 6, 8, 10, 12]
  - Pattern: +2 cada vez
  - Prediction: siguiente dato 14
  - Accuracy: 92% (dato del mapa, no se deriva aquí)
  - Epochs: 12/20 vueltas de práctica

Modelo: la secuencia es aritmética de diferencia 2. Con n el
paso (n = 0, 1, 2, ...), el término es:
  f(n) = 2*n + 2
  f(0) = 2, f(1) = 4, ..., f(5) = 12, f(6) = 14
Es el modelo, no una medición: el mapa solo da 6 datos y el
patrón +2, no una curva de entrenamiento real.

Límites dichos de frente: el 92% es el dato del mapa; sin
el conteo de aciertos y pruebas no se puede recomponer
cuántos aciertos son (92 de 100 sería una suposición).
Los 12/20 epochs son vueltas de práctica del mapa, no
épocas de un entrenamiento real con pérdida medida.
No se proyecta más allá del siguiente dato sin más datos:
f(6) = 14 es la predicción del patrón, no una garantía.
"""
from __future__ import annotations

# Datos del mapa.
DATOS = [2.0, 4.0, 6.0, 8.0, 10.0, 12.0]
PASO = 2.0
ACCURACY_PORCIENTO = 92.0
EPOCHS_HECHOS = 12
EPOCHS_TOTAL = 20
PASOS = [
    "Training Data",
    "Pattern",
    "Prediction",
    "Model",
    "Accuracy",
    "Epochs",
    "Test",
    "Improve",
    "Play",
    "Inngenius",
]


def modelo(x: float) -> float:
    """f(x) = 2*x + 2, el modelo del patrón +2."""
    return 2.0 * float(x) + 2.0


def termino(n: int) -> float:
    """Término n de la secuencia (n = 0, 1, 2, ...)."""
    if n < 0:
        raise ValueError("n debe ser >= 0")
    return modelo(float(n))


def secuencia(n_terminos: int = len(DATOS)) -> list[float]:
    """Primeros n_terminos de la secuencia."""
    if n_terminos < 1:
        raise ValueError("n_terminos debe ser >= 1")
    return [termino(n) for n in range(n_terminos)]


def siguiente_dato() -> float:
    """Predicción del siguiente dato: f(6) = 14."""
    return termino(len(DATOS))


def predecir(x: float) -> float:
    """Predicción del modelo para el paso x."""
    return modelo(x)


def accuracy_decimal(accuracy: float = ACCURACY_PORCIENTO) -> float:
    """Accuracy en decimal: 92% -> 0.92."""
    if not 0 <= accuracy <= 100:
        raise ValueError("accuracy debe estar en [0, 100]")
    return float(accuracy) / 100.0


def tasa_error(accuracy: float = ACCURACY_PORCIENTO) -> float:
    """Tasa de error: 1 - accuracy = 8% con el dato del mapa."""
    return 1.0 - accuracy_decimal(accuracy)


def progreso_epochs(
    hechos: int = EPOCHS_HECHOS, total: int = EPOCHS_TOTAL
) -> float:
    """Progreso de entrenamiento: 12/20 = 0.6 = 60%."""
    if total <= 0:
        raise ValueError("total de epochs debe ser > 0")
    if not 0 <= hechos <= total:
        raise ValueError("epochs hechos debe estar en [0, total]")
    return float(hechos) / float(total)


def epochs_restantes(
    hechos: int = EPOCHS_HECHOS, total: int = EPOCHS_TOTAL
) -> int:
    """Epochs que faltan: 20 - 12 = 8."""
    if total <= 0:
        raise ValueError("total de epochs debe ser > 0")
    if not 0 <= hechos <= total:
        raise ValueError("epochs hechos debe estar en [0, total]")
    return int(total) - int(hechos)


def resumen_ml_kids() -> dict:
    """Todos los números del caso, en un dict."""
    return {
        "datos": list(DATOS),
        "paso": PASO,
        "n_datos": len(DATOS),
        "siguiente_dato": siguiente_dato(),
        "prediccion_12": predecir(12.0),
        "accuracy_porciento": ACCURACY_PORCIENTO,
        "accuracy_decimal": accuracy_decimal(),
        "tasa_error": tasa_error(),
        "epochs_hechos": EPOCHS_HECHOS,
        "epochs_total": EPOCHS_TOTAL,
        "epochs_restantes": epochs_restantes(),
        "progreso_epochs": progreso_epochs(),
        "pasos": list(PASOS),
        "n_pasos": len(PASOS),
    }
