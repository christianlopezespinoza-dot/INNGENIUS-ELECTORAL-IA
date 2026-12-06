"""Modelos de datos para indicadores INEGI.

Representan la respuesta de la API BISE/BIE ya parseada,
sin dependencias externas — solo stdlib.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import List, Optional


@dataclass
class Observacion:
    """Una observación puntual de un indicador (periodo + valor).

    Attributes
    ----------
    periodo:
        Periodo de la observación (ej. '2020', '2020/01').
    valor:
        Valor numérico. None si la API devolvió un valor no numérico.
    unidad:
        Unidad de medida reportada por la API (si está disponible).
    """

    periodo: str
    valor: Optional[float]
    unidad: str = ""

    def to_dict(self) -> dict:
        """Serializa a diccionario."""
        return {
            "periodo": self.periodo,
            "valor": self.valor,
            "unidad": self.unidad,
        }


@dataclass
class Indicador:
    """Indicador INEGI con su serie de observaciones.

    Attributes
    ----------
    clave:
        Clave BIE del indicador (ej. '1002000001').
    nombre:
        Nombre corto del indicador (ej. 'poblacion_total').
    descripcion:
        Descripción larga devuelta por la API.
    geo:
        Clave geográfica consultada (ej. '00', '07', '07101').
    unidad:
        Unidad de medida (ej. 'Personas', 'Porcentaje').
    observaciones:
        Lista de observaciones ordenadas del más reciente al más antiguo.
    fuente:
        Identificador de la fuente ('INEGI_API_BISE').
    """

    clave: str
    nombre: str
    descripcion: str
    geo: str
    unidad: str = ""
    observaciones: List[Observacion] = field(default_factory=list)
    fuente: str = "INEGI_API_BISE"

    @property
    def ultimo_valor(self) -> Optional[float]:
        """Valor de la observación más reciente. None si no hay datos."""
        for obs in self.observaciones:
            if obs.valor is not None:
                return obs.valor
        return None

    @property
    def ultimo_periodo(self) -> Optional[str]:
        """Periodo de la observación más reciente."""
        if self.observaciones:
            return self.observaciones[0].periodo
        return None

    def valor_en(self, periodo: str) -> Optional[float]:
        """Devuelve el valor de un periodo específico. None si no existe."""
        for obs in self.observaciones:
            if obs.periodo == periodo:
                return obs.valor
        return None

    def to_dict(self) -> dict:
        """Serializa a diccionario para exportación o caché."""
        return {
            "clave": self.clave,
            "nombre": self.nombre,
            "descripcion": self.descripcion,
            "geo": self.geo,
            "unidad": self.unidad,
            "ultimo_periodo": self.ultimo_periodo,
            "ultimo_valor": self.ultimo_valor,
            "num_observaciones": len(self.observaciones),
            "observaciones": [o.to_dict() for o in self.observaciones],
            "fuente": self.fuente,
        }

    @classmethod
    def desde_api(cls, raw: dict, clave: str, geo: str,
                  nombre: str = "") -> "Indicador":
        """Construye un Indicador desde la respuesta cruda de la API BISE.

        Parameters
        ----------
        raw:
            Dict de una serie dentro de 'Series' en la respuesta JSON.
        clave:
            Clave BIE del indicador.
        geo:
            Clave geográfica consultada.
        nombre:
            Nombre corto (si se conoce de antemano).
        """
        descripcion = raw.get("INDICADOR_NOMBRE", raw.get("INDICADOR", ""))
        unidad = raw.get("UNIT", "")

        observaciones = []
        for obs_raw in raw.get("OBSERVATIONS", []):
            periodo = obs_raw.get("TIME_PERIOD", "")
            raw_val = obs_raw.get("OBS_VALUE")
            try:
                valor: Optional[float] = float(raw_val) if raw_val not in (
                    None, "", "null", "N/A"
                ) else None
            except (ValueError, TypeError):
                valor = None
            observaciones.append(Observacion(
                periodo=periodo,
                valor=valor,
                unidad=unidad,
            ))

        return cls(
            clave=clave,
            nombre=nombre or clave,
            descripcion=descripcion,
            geo=geo,
            unidad=unidad,
            observaciones=observaciones,
        )
