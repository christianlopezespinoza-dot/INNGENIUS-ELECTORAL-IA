"""Modelos de datos electorales geoespaciales."""
from .seccion import Seccion, SeccionGeo
from .casilla import Casilla
from .distrito import Distrito
from .indicadores import DatoElectoral, IndicadoresSeccion
from .resultado_partido import ResultadoPartido

__all__ = ["Seccion", "SeccionGeo", "Casilla", "Distrito",
           "DatoElectoral", "IndicadoresSeccion", "ResultadoPartido"]
