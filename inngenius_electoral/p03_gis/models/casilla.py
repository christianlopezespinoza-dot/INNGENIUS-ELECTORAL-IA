"""Modelo de Casilla Electoral."""

from dataclasses import dataclass
from enum import Enum
from typing import Optional


class TipoCasilla(str, Enum):
    """Tipo de casilla según clasificación INE."""
    BASICA = "BASICA"
    CONTIGUA = "CONTIGUA"
    EXTRAORDINARIA = "EXTRAORDINARIA"
    ESPECIAL = "ESPECIAL"


@dataclass
class Casilla:
    """Casilla electoral — punto de votación dentro de una sección.

    Attributes
    ----------
    id_casilla:
        Identificador único generado (entidad_municipio_seccion_tipo_num).
    clave_seccion:
        Sección a la que pertenece.
    tipo:
        Tipo de casilla (básica, contigua, extraordinaria, especial).
    numero:
        Número de casilla dentro de la sección y tipo.
    ubicacion:
        Descripción textual del lugar de instalación.
    lat:
        Latitud GPS del punto de instalación (si disponible).
    lon:
        Longitud GPS del punto de instalación (si disponible).
    lista_nominal_asignada:
        Electores asignados a esta casilla.
    fuente:
        Identificador de la fuente de datos.
    """

    id_casilla: str
    clave_seccion: int
    tipo: TipoCasilla
    numero: int
    ubicacion: str = ""
    lat: Optional[float] = None
    lon: Optional[float] = None
    lista_nominal_asignada: int = 0
    fuente: str = ""

    def __post_init__(self) -> None:
        if self.clave_seccion <= 0:
            raise ValueError(f"clave_seccion debe ser positiva: {self.clave_seccion}")
        if self.numero <= 0:
            raise ValueError(f"numero de casilla debe ser positivo: {self.numero}")
        if self.lista_nominal_asignada < 0:
            raise ValueError("lista_nominal_asignada no puede ser negativa")

    def tiene_coordenadas(self) -> bool:
        """True si la casilla tiene coordenadas GPS registradas."""
        return self.lat is not None and self.lon is not None

    def to_dict(self) -> dict:
        """Serializa a diccionario."""
        return {
            "id_casilla": self.id_casilla,
            "clave_seccion": self.clave_seccion,
            "tipo": self.tipo.value,
            "numero": self.numero,
            "ubicacion": self.ubicacion,
            "lat": self.lat,
            "lon": self.lon,
            "lista_nominal_asignada": self.lista_nominal_asignada,
            "fuente": self.fuente,
        }
