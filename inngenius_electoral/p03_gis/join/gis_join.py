"""Motor de join entre capa geoespacial (SeccionGeo) y datos tabulares (DatoElectoral).

La llave de unión es clave_completa = entidad(2) + distrito_local(2) + municipio(3) + seccion(4).

Tipos de join soportados
------------------------
INNER  — solo secciones presentes en ambas capas.
LEFT   — todas las secciones geoespaciales; sin datos tabulares → indicadores None.
RIGHT  — todos los datos tabulares; sin geometría → tiene_geometria=False.
OUTER  — unión completa de ambas capas.
"""

from dataclasses import dataclass, field
from enum import Enum
from typing import Dict, List, Optional

from ..models.seccion import SeccionGeo
from ..models.indicadores import DatoElectoral, IndicadoresSeccion
from ..models.resultado_partido import ResultadoPartido
from .indicadores_calc import calcular_indicadores


class TipoJoin(str, Enum):
    """Tipo de join entre capas."""
    INNER = "INNER"
    LEFT = "LEFT"
    RIGHT = "RIGHT"
    OUTER = "OUTER"


@dataclass
class JoinReport:
    """Reporte de resultado del join.

    Attributes
    ----------
    total_secciones_geo:
        Secciones en la capa geoespacial.
    total_datos_tabulares:
        Filas en la capa tabular.
    matches:
        Claves presentes en ambas capas.
    solo_geo:
        Claves solo en la capa geoespacial (sin datos tabulares).
    solo_tabular:
        Claves solo en datos tabulares (sin geometría).
    resultados:
        Lista de IndicadoresSeccion producidos por el join.
    """

    total_secciones_geo: int = 0
    total_datos_tabulares: int = 0
    matches: int = 0
    solo_geo: int = 0
    solo_tabular: int = 0
    resultados: List[IndicadoresSeccion] = field(default_factory=list)

    @property
    def tasa_cobertura_geo(self) -> float:
        """Porcentaje de datos tabulares que tienen geometría."""
        if self.total_datos_tabulares == 0:
            return 0.0
        return round((self.matches / self.total_datos_tabulares) * 100, 2)

    @property
    def tasa_cobertura_tabular(self) -> float:
        """Porcentaje de secciones geoespaciales que tienen datos tabulares."""
        if self.total_secciones_geo == 0:
            return 0.0
        return round((self.matches / self.total_secciones_geo) * 100, 2)

    def resumen(self) -> str:
        """Resumen legible del join."""
        return (
            f"GIS JOIN — {self.matches} matches | "
            f"{self.solo_geo} solo-geo | {self.solo_tabular} solo-tabular | "
            f"cobertura geo: {self.tasa_cobertura_geo}% | "
            f"cobertura tabular: {self.tasa_cobertura_tabular}%"
        )


class GisJoin:
    """Une capas geoespaciales con datos tabulares por clave_completa.

    Parameters
    ----------
    tipo:
        Tipo de join (LEFT por defecto — conserva toda la geometría).
    """

    def __init__(self, tipo: TipoJoin = TipoJoin.LEFT):
        """Inicializa el motor de join."""
        self.tipo = tipo

    def join(
        self,
        secciones_geo: List[SeccionGeo],
        datos_tabulares: List[DatoElectoral],
        resultados_partido: Optional[List[ResultadoPartido]] = None,
    ) -> JoinReport:
        """Ejecuta el join y calcula indicadores.

        Parameters
        ----------
        secciones_geo:
            Capa geoespacial — lista de SeccionGeo.
        datos_tabulares:
            Capa tabular — lista de DatoElectoral.
        resultados_partido:
            Opcional — lista de ResultadoPartido para calcular competitividad.

        Returns
        -------
        JoinReport:
            Reporte con los indicadores calculados por sección.
        """
        # Indexar por clave_completa
        idx_geo: Dict[str, SeccionGeo] = {s.clave_completa: s for s in secciones_geo}
        idx_tab: Dict[str, DatoElectoral] = {d.clave_completa: d for d in datos_tabulares}

        # Indexar resultados por partido si se proporcionan
        idx_partidos: Dict[str, List[ResultadoPartido]] = {}
        if resultados_partido:
            for rp in resultados_partido:
                idx_partidos.setdefault(rp.clave_completa, []).append(rp)

        todas_las_claves = self._claves_segun_tipo(set(idx_geo), set(idx_tab))

        resultados: List[IndicadoresSeccion] = []

        for clave in sorted(todas_las_claves):
            geo = idx_geo.get(clave)
            tab = idx_tab.get(clave)
            partidos = idx_partidos.get(clave, [])
            indicador = calcular_indicadores(clave, geo, tab, partidos)
            resultados.append(indicador)

        # Construir reporte
        claves_geo = set(idx_geo)
        claves_tab = set(idx_tab)
        matches = claves_geo & claves_tab

        report = JoinReport(
            total_secciones_geo=len(secciones_geo),
            total_datos_tabulares=len(datos_tabulares),
            matches=len(matches),
            solo_geo=len(claves_geo - claves_tab),
            solo_tabular=len(claves_tab - claves_geo),
            resultados=resultados,
        )
        return report

    def _claves_segun_tipo(self, claves_geo: set, claves_tab: set) -> set:
        """Devuelve el conjunto de claves a procesar según el tipo de join."""
        if self.tipo == TipoJoin.INNER:
            return claves_geo & claves_tab
        if self.tipo == TipoJoin.LEFT:
            return claves_geo
        if self.tipo == TipoJoin.RIGHT:
            return claves_tab
        return claves_geo | claves_tab  # OUTER
