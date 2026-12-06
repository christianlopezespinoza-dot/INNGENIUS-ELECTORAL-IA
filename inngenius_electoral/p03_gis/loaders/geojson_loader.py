"""Cargador de secciones electorales desde GeoJSON oficial del INE/IEPC.

Formato esperado: FeatureCollection con features de tipo Polygon/MultiPolygon.
Propiedades mínimas por feature:
    ENTIDAD (o CVE_ENT), MUNICIPIO (o CVE_MUN), SECCION (o CVE_SECC),
    DISTRITO_LOCAL, DISTRITO_FEDERAL
"""

import json
from pathlib import Path
from typing import List, Optional

from shapely.geometry import shape
from shapely import wkt as shapely_wkt

from ..models.seccion import SeccionGeo, EstadoVigencia


PROP_MAP = {
    "ENTIDAD": ["ENTIDAD", "CVE_ENT", "cve_ent"],
    "MUNICIPIO": ["MUNICIPIO", "CVE_MUN", "cve_mun"],
    "SECCION": ["SECCION", "CVE_SECC", "cve_secc", "CLAVE_SECC"],
    "DISTRITO_LOCAL": ["DISTRITO_LOCAL", "DIST_LOCAL", "dist_local"],
    "DISTRITO_FEDERAL": ["DISTRITO_FEDERAL", "DIST_FED", "dist_fed"],
    "MUNICIPIO_NOMBRE": ["MUNICIPIO_NOMBRE", "NOM_MUN", "nom_mun", "MUNICIPIO_N"],
    "LISTA_NOMINAL": ["LISTA_NOMINAL", "LN", "ln"],
}


def _get_prop(props: dict, key: str, default=None):
    """Busca una propiedad en el diccionario usando múltiples alias."""
    for alias in PROP_MAP.get(key, [key]):
        if alias in props:
            return props[alias]
    return default


class GeoJsonLoader:
    """Carga secciones electorales con geometría desde un archivo GeoJSON.

    Parameters
    ----------
    fuente:
        Identificador de la fuente (ej. 'INE_MGE_2024').
    srs:
        Sistema de referencia espacial del archivo (default: EPSG:4326).
    """

    def __init__(self, fuente: str = "GEOJSON_INE", srs: str = "EPSG:4326"):
        """Inicializa el cargador."""
        self.fuente = fuente
        self.srs = srs

    def load(self, path: str) -> List[SeccionGeo]:
        """Carga secciones con geometría desde el archivo GeoJSON.

        Parameters
        ----------
        path:
            Ruta al archivo GeoJSON.

        Returns
        -------
        List[SeccionGeo]:
            Lista de secciones con geometría cargadas.

        Raises
        ------
        FileNotFoundError:
            Si el archivo no existe.
        ValueError:
            Si el GeoJSON no es una FeatureCollection válida.
        """
        p = Path(path)
        if not p.exists():
            raise FileNotFoundError(f"Archivo no encontrado: {path}")

        with open(p, encoding="utf-8") as f:
            data = json.load(f)

        if data.get("type") != "FeatureCollection":
            raise ValueError("El GeoJSON debe ser de tipo FeatureCollection")

        secciones = []
        for i, feature in enumerate(data.get("features", [])):
            try:
                sec = self._parse_feature(feature)
                if sec:
                    secciones.append(sec)
            except (ValueError, KeyError, TypeError) as e:
                print(f"[WARN] Feature {i} ignorada: {e}")

        return secciones

    def _parse_feature(self, feature: dict) -> Optional[SeccionGeo]:
        """Convierte un feature GeoJSON en SeccionGeo."""
        props = feature.get("properties", {})
        geom_dict = feature.get("geometry")

        entidad = int(_get_prop(props, "ENTIDAD", 0))
        municipio = int(_get_prop(props, "MUNICIPIO", 0))
        seccion = int(_get_prop(props, "SECCION", 0))
        dist_local = int(_get_prop(props, "DISTRITO_LOCAL", 0))
        dist_federal = int(_get_prop(props, "DISTRITO_FEDERAL", 0))
        municipio_nombre = str(_get_prop(props, "MUNICIPIO_NOMBRE", ""))
        lista_nominal = int(_get_prop(props, "LISTA_NOMINAL", 0))

        if seccion == 0:
            raise ValueError("SECCION no encontrada o es 0 en las propiedades")

        # Procesar geometría
        geometry_wkt = ""
        area_km2 = 0.0
        centroid_lat = 0.0
        centroid_lon = 0.0

        if geom_dict:
            geom = shape(geom_dict)
            geometry_wkt = geom.wkt
            area_km2 = round(geom.area * 111_320 ** 2 / 1_000_000, 4)
            centroid = geom.centroid
            centroid_lat = round(centroid.y, 6)
            centroid_lon = round(centroid.x, 6)

        return SeccionGeo(
            clave_seccion=seccion,
            entidad_id=entidad,
            municipio_id=municipio,
            distrito_local_id=dist_local,
            distrito_federal_id=dist_federal,
            nombre_municipio=municipio_nombre,
            lista_nominal=lista_nominal,
            vigencia=EstadoVigencia.VIGENTE,
            fuente=self.fuente,
            geometry_wkt=geometry_wkt,
            srs=self.srs,
            area_km2=area_km2,
            centroid_lat=centroid_lat,
            centroid_lon=centroid_lon,
        )
