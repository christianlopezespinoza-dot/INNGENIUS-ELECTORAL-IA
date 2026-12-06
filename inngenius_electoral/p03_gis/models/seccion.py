"""Modelo de Sección Electoral — unidad territorial fundamental de INNGENIUS Electoral IA."""

from dataclasses import dataclass, field
from datetime import date
from typing import Optional
from enum import Enum


class EstadoVigencia(str, Enum):
    """Vigencia territorial de la sección."""
    VIGENTE = "VIGENTE"
    SUPRIMIDA = "SUPRIMIDA"
    FUSIONADA = "FUSIONADA"
    MODIFICADA = "MODIFICADA"


@dataclass
class Seccion:
    """Sección electoral sin geometría — datos administrativos puros.

    La sección electoral es la unidad territorial fundamental del sistema.
    Corresponde a la definición oficial del INE/IEPC.

    Attributes
    ----------
    clave_seccion:
        Clave numérica única de la sección (asignada por el INE).
    entidad_id:
        Clave INEGI del estado (07 = Chiapas).
    municipio_id:
        Clave INEGI del municipio dentro del estado.
    distrito_local_id:
        Clave del distrito electoral local.
    distrito_federal_id:
        Clave del distrito electoral federal.
    nombre_municipio:
        Nombre oficial del municipio.
    lista_nominal:
        Ciudadanos en lista nominal según el último corte disponible.
    vigencia:
        Estado de vigencia territorial.
    fecha_inicio:
        Fecha desde la cual la sección existe con esta configuración.
    fecha_fin:
        Fecha en que la sección dejó de estar vigente (None si activa).
    fuente:
        Identificador de la fuente de datos (ej. 'INE_MGE_2024').
    """

    clave_seccion: int
    entidad_id: int
    municipio_id: int
    distrito_local_id: int
    distrito_federal_id: int
    nombre_municipio: str
    lista_nominal: int = 0
    vigencia: EstadoVigencia = EstadoVigencia.VIGENTE
    fecha_inicio: Optional[date] = None
    fecha_fin: Optional[date] = None
    fuente: str = ""

    def __post_init__(self) -> None:
        """Valida invariantes del modelo."""
        if self.clave_seccion <= 0:
            raise ValueError(f"clave_seccion debe ser positiva: {self.clave_seccion}")
        if not (1 <= self.entidad_id <= 32):
            raise ValueError(f"entidad_id fuera de rango (1-32): {self.entidad_id}")
        if self.lista_nominal < 0:
            raise ValueError(f"lista_nominal no puede ser negativa: {self.lista_nominal}")
        if self.fecha_fin and self.fecha_inicio and self.fecha_fin < self.fecha_inicio:
            raise ValueError("fecha_fin no puede ser anterior a fecha_inicio")

    @property
    def esta_vigente(self) -> bool:
        """True si la sección está actualmente vigente."""
        return self.vigencia == EstadoVigencia.VIGENTE

    @property
    def clave_completa(self) -> str:
        """Clave compuesta oficial INE: entidad(2) + distrito_local(2) + municipio(3) + seccion(4).

        Ejemplo: entidad=7, distrito_local=3, municipio=101, seccion=1001
                 → '0703101' + '1001' → '07031011001'

        Esta clave es la llave de join entre capas geoespaciales y datos tabulares.
        """
        return (
            f"{self.entidad_id:02d}"
            f"{self.distrito_local_id:02d}"
            f"{self.municipio_id:03d}"
            f"{self.clave_seccion:04d}"
        )

    def to_dict(self) -> dict:
        """Serializa a diccionario para exportación."""
        return {
            "clave_seccion": self.clave_seccion,
            "clave_completa": self.clave_completa,
            "entidad_id": self.entidad_id,
            "municipio_id": self.municipio_id,
            "distrito_local_id": self.distrito_local_id,
            "distrito_federal_id": self.distrito_federal_id,
            "nombre_municipio": self.nombre_municipio,
            "lista_nominal": self.lista_nominal,
            "vigencia": self.vigencia.value,
            "fecha_inicio": self.fecha_inicio.isoformat() if self.fecha_inicio else None,
            "fecha_fin": self.fecha_fin.isoformat() if self.fecha_fin else None,
            "fuente": self.fuente,
        }


@dataclass
class SeccionGeo(Seccion):
    """Sección electoral con geometría geoespacial.

    Extiende Seccion con la geometría oficial del Marco Geográfico Electoral.
    La geometría se almacena como WKT (Well-Known Text) para portabilidad.

    Attributes
    ----------
    geometry_wkt:
        Geometría en formato WKT (ej. POLYGON((...))).
    srs:
        Sistema de referencia espacial (default: EPSG:4326 — WGS84).
    area_km2:
        Superficie calculada de la sección en km².
    centroid_lat:
        Latitud del centroide.
    centroid_lon:
        Longitud del centroide.
    """

    geometry_wkt: str = ""
    srs: str = "EPSG:4326"
    area_km2: float = 0.0
    centroid_lat: float = 0.0
    centroid_lon: float = 0.0

    def tiene_geometria(self) -> bool:
        """True si la sección tiene geometría cargada."""
        return bool(self.geometry_wkt)

    def to_dict(self) -> dict:
        """Serializa incluyendo campos geoespaciales."""
        d = super().to_dict()
        d.update({
            "geometry_wkt": self.geometry_wkt,
            "srs": self.srs,
            "area_km2": self.area_km2,
            "centroid_lat": self.centroid_lat,
            "centroid_lon": self.centroid_lon,
        })
        return d
