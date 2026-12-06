"""Los 6 agentes de INNGENIUS para investigación."""
from dataclasses import dataclass


@dataclass
class Agente:
    nombre: str
    rol: str
    tarea: str


AGENTES = [
    Agente("Explorador", "Buscar", "Busca información, ejemplos y fuentes."),
    Agente("Analista", "Entender", "Encuentra el patrón y explica el porqué."),
    Agente("Verificador", "Revisar", "Revisa cálculos, pasos y fuentes. No deja pasar errores."),
    Agente("Sintetizador", "Resumir", "Resume en pasos claros, al estilo Fuenlabrada."),
    Agente("Orquestador", "Coordinar", "Coordina a los demás y decide el siguiente paso."),
    Agente("Crítico", "Mejorar", "Busca qué puede fallar y cómo mejorarlo."),
]

FLUJO = ["IDEA", "INVESTIGAR", "ESQUEMA", "PUBLICAR"]


def flujo_simple(idea: str) -> list[str]:
    """Devuelve el flujo de automatización para una idea."""
    return [f"{paso}: {idea}" for paso in FLUJO]
