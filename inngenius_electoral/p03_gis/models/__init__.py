"""Modelos de datos electorales geoespaciales."""
from .seccion import Seccion, SeccionGeo
from .casilla import Casilla
from .distrito import Distrito

__all__ = ["Seccion", "SeccionGeo", "Casilla", "Distrito"]
