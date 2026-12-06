"""Modelo de resultado por partido en una sección electoral."""

from dataclasses import dataclass


@dataclass
class ResultadoPartido:
    """Votos obtenidos por un partido en una sección específica.

    Attributes
    ----------
    clave_completa:
        Clave compuesta INE de la sección.
    partido:
        Siglas del partido o coalición.
    votos:
        Número de votos obtenidos.
    fuente:
        Identificador de la fuente del dato.
    """

    clave_completa: str
    partido: str
    votos: int
    fuente: str = ""

    def __post_init__(self) -> None:
        if not self.clave_completa or len(self.clave_completa) != 11:
            raise ValueError(f"clave_completa inválida: '{self.clave_completa}'")
        if not self.partido:
            raise ValueError("partido no puede estar vacío")
        if self.votos < 0:
            raise ValueError(f"votos no puede ser negativo: {self.votos}")

    def to_dict(self) -> dict:
        """Serializa a diccionario."""
        return {
            "clave_completa": self.clave_completa,
            "partido": self.partido,
            "votos": self.votos,
            "fuente": self.fuente,
        }
