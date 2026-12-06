"""Modelo de Distrito Electoral."""

from dataclasses import dataclass, field
from enum import Enum
from typing import List, Optional


class TipoDistrito(str, Enum):
    """Tipo de circunscripción electoral."""
    FEDERAL = "FEDERAL"
    LOCAL = "LOCAL"


@dataclass
class Distrito:
    """Distrito electoral — agrupación de secciones.

    Attributes
    ----------
    clave_distrito:
        Número de distrito dentro de la entidad.
    entidad_id:
        Clave INEGI del estado (07 = Chiapas).
    tipo:
        Federal o local.
    cabecera:
        Municipio cabecera del distrito.
    num_secciones:
        Número de secciones que lo integran (referencial).
    fuente:
        Identificador de la fuente de datos.
    """

    clave_distrito: int
    entidad_id: int
    tipo: TipoDistrito
    cabecera: str = ""
    num_secciones: int = 0
    fuente: str = ""

    def __post_init__(self) -> None:
        if self.clave_distrito <= 0:
            raise ValueError(f"clave_distrito debe ser positiva: {self.clave_distrito}")
        if not (1 <= self.entidad_id <= 32):
            raise ValueError(f"entidad_id fuera de rango: {self.entidad_id}")

    def to_dict(self) -> dict:
        """Serializa a diccionario."""
        return {
            "clave_distrito": self.clave_distrito,
            "entidad_id": self.entidad_id,
            "tipo": self.tipo.value,
            "cabecera": self.cabecera,
            "num_secciones": self.num_secciones,
            "fuente": self.fuente,
        }
