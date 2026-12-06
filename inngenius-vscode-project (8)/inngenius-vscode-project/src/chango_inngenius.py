"""Caso H — De Chango a Inngenius: el mapa del dueño de negocio con IA.

Fuente: mapa 'De Chango a Inngenius' (compartido por Christian el
2026-12-02). Resumen en docs/MAPA_CHANGO_A_INNGENIUS.md. Datos del
mapa, sin inventar nada más:
  - 10 niveles: Fundamentos Chango, Mentalidad, Prompts Millonarios,
    Sistemas, Ventas con IA, Automatiza tu Chamba, Crea Contenido,
    Escala, Monetiza, Conviértete en Inngenius
  - Sistema de progreso: 100 puntos, 10 por nivel completado
  - Flujo: IDEA -> INVESTIGAR -> ESQUEMA -> PUBLICAR (4 pasos)
  - Consejo del mapa: automatiza 1 tarea diaria

Modelo: con n el nivel completado (n = 0, 1, ..., 10), los puntos son:
  p(n) = 10*n
  p(0) = 0, p(1) = 10, ..., p(10) = 100
Es el medidor de evolución del mapa, no una medición: el mapa solo
da 10 niveles y 10 puntos por nivel, no una curva de avance real.

Límites dichos de frente: llegar a 100 puntos es la meta del mapa,
no una garantía de resultado de negocio. El flujo tiene 4 pasos;
repartir 100% entre ellos a 25% por paso es un reparto equitativo,
no un dato del mapa. 'Automatiza 1 tarea diaria' es el consejo del
mapa: 7 tareas en 7 días y 30 en 30 días son cuentas, no mediciones.
"""
from __future__ import annotations

# Datos del mapa.
PUNTOS_POR_NIVEL = 10
TOTAL_PUNTOS = 100
TOTAL_NIVELES = 10
TAREAS_POR_DIA = 1
NIVELES = [
    "Fundamentos Chango",
    "Mentalidad",
    "Prompts Millonarios",
    "Sistemas",
    "Ventas con IA",
    "Automatiza tu Chamba",
    "Crea Contenido",
    "Escala",
    "Monetiza",
    "Conviértete en Inngenius",
]
FLUJO = ["IDEA", "INVESTIGAR", "ESQUEMA", "PUBLICAR"]


def modelo(x: float) -> float:
    """p(x) = 10*x, los puntos del medidor de evolución."""
    return 10.0 * float(x)


def puntos(nivel: int) -> float:
    """Puntos al completar el nivel n (n = 0, 1, ..., 10)."""
    if not isinstance(nivel, int) or isinstance(nivel, bool):
        raise ValueError("nivel debe ser un entero")
    if not 0 <= nivel <= TOTAL_NIVELES:
        raise ValueError("nivel debe estar en [0, 10]")
    return modelo(float(nivel))


def progreso(nivel: int) -> float:
    """Progreso en decimal: nivel 5 -> 0.5 = 50%."""
    return puntos(nivel) / float(TOTAL_PUNTOS)


def puntos_restantes(nivel: int) -> float:
    """Puntos que faltan para 100: en nivel 7 faltan 30."""
    return float(TOTAL_PUNTOS) - puntos(nivel)


def nivel_desde_puntos(puntos_totales: float) -> float:
    """Nivel que corresponde a unos puntos: 70 puntos -> nivel 7."""
    if not 0 <= float(puntos_totales) <= TOTAL_PUNTOS:
        raise ValueError("puntos debe estar en [0, 100]")
    return float(puntos_totales) / float(PUNTOS_POR_NIVEL)


def avance_flujo(paso: int) -> float:
    """Avance del flujo IDEA -> INVESTIGAR -> ESQUEMA -> PUBLICAR.

    paso es el índice 0..3 del paso ya hecho. Reparto equitativo:
    cada paso vale 1/4 = 0.25; tras ESQUEMA (paso 2) van 3/4 = 0.75.
    """
    if not isinstance(paso, int) or isinstance(paso, bool):
        raise ValueError("paso debe ser un entero")
    if not 0 <= paso < len(FLUJO):
        raise ValueError("paso debe estar en [0, 3]")
    return float(paso + 1) / float(len(FLUJO))


def tareas_automatizadas(dias: int) -> int:
    """Tareas automatizadas a 1 por día: 7 días -> 7, 30 días -> 30."""
    if not isinstance(dias, int) or isinstance(dias, bool):
        raise ValueError("dias debe ser un entero")
    if dias < 0:
        raise ValueError("dias debe ser >= 0")
    return int(dias) * TAREAS_POR_DIA


def resumen_chango() -> dict:
    """Todos los números del caso, en un dict."""
    return {
        "niveles": list(NIVELES),
        "n_niveles": len(NIVELES),
        "puntos_por_nivel": PUNTOS_POR_NIVEL,
        "total_puntos": TOTAL_PUNTOS,
        "puntos_nivel_0": puntos(0),
        "puntos_nivel_5": puntos(5),
        "puntos_nivel_10": puntos(10),
        "progreso_nivel_5": progreso(5),
        "puntos_restantes_nivel_7": puntos_restantes(7),
        "flujo": list(FLUJO),
        "n_pasos_flujo": len(FLUJO),
        "avance_flujo_esquema": avance_flujo(2),
        "tareas_7_dias": tareas_automatizadas(7),
        "tareas_30_dias": tareas_automatizadas(30),
    }
