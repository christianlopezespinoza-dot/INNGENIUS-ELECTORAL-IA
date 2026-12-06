"""Integración con la API de Indicadores del INEGI (BISE/BIE).

Uso rápido:
    from src.integrations.inegi import InegiClient
    client = InegiClient()
    obs = client.get_indicador("1002000001", geo="07101")
    print(obs)
"""
from .inegi_client import InegiClient
from .indicators import Indicador, Observacion
from .validators import validar_respuesta, validar_indicador_id, validar_geo

__all__ = [
    "InegiClient",
    "Indicador",
    "Observacion",
    "validar_respuesta",
    "validar_indicador_id",
    "validar_geo",
]
