"""Modelos de indicadores electorales por sección.

Indicadores calculados sobre el join entre capa geoespacial
y datos tabulares, usando clave_completa como llave.

Fórmulas oficiales INNGENIUS
-----------------------------
participacion_pct  = votos_emitidos / lista_nominal × 100
pct_partido        = votos_partido / votos_validos × 100
margen             = %_ganador − %_segundo_lugar  (pp)
"""

from dataclasses import dataclass, field
from typing import Dict, Optional


@dataclass
class DatoElectoral:
    """Fila tabular de datos electorales por sección.

    Representa una fila del CSV de resultados o padrón del INE.
    Se une a SeccionGeo mediante clave_completa.

    Attributes
    ----------
    clave_completa:
        Clave compuesta INE: entidad(2)+distrito(2)+municipio(3)+seccion(4).
    lista_nominal:
        Ciudadanos en lista nominal.
    votos_totales:
        Total de votos emitidos (nulos + válidos).
    votos_validos:
        Votos válidos (excluye nulos y no registrados).
    votos_nulos:
        Votos nulos.
    votos_candidato_nr:
        Votos a candidatos no registrados.
    casillas_totales:
        Número de casillas instaladas.
    casillas_cubiertas:
        Casillas con representante de partido asignado.
    fuente:
        Identificador de la fuente del dato.
    """

    clave_completa: str
    lista_nominal: int = 0
    votos_emitidos: int = 0       # boletas depositadas en urna
    votos_validos: int = 0        # votos_emitidos − nulos − candidatos_nr
    votos_nulos: int = 0
    votos_candidato_nr: int = 0
    casillas_totales: int = 0
    casillas_cubiertas: int = 0
    fuente: str = ""

    def __post_init__(self) -> None:
        if not self.clave_completa:
            raise ValueError("clave_completa no puede estar vacía")
        if len(self.clave_completa) != 11:
            raise ValueError(
                f"clave_completa debe tener 11 dígitos: '{self.clave_completa}' "
                f"(entidad 2 + distrito 2 + municipio 3 + seccion 4)"
            )
        if not self.clave_completa.isdigit():
            raise ValueError(f"clave_completa debe ser numérica: '{self.clave_completa}'")
        for campo in ("lista_nominal", "votos_emitidos", "votos_validos",
                      "votos_nulos", "votos_candidato_nr",
                      "casillas_totales", "casillas_cubiertas"):
            if getattr(self, campo) < 0:
                raise ValueError(f"{campo} no puede ser negativo")


@dataclass
class IndicadoresSeccion:
    """Indicadores electorales calculados para una sección.

    Se obtiene del join entre SeccionGeo y DatoElectoral
    mediante clave_completa. Todos los valores son None si
    el dato de origen no estaba disponible para esa sección.

    Attributes
    ----------
    clave_completa:
        Llave de join — identifica la sección unívocamente.
    clave_seccion:
        Número de sección (componente final de clave_completa).
    entidad_id:
        Clave INEGI del estado.
    municipio_id:
        Clave INEGI del municipio.
    distrito_local_id:
        Clave del distrito local.
    nombre_municipio:
        Nombre del municipio.
    lista_nominal:
        Ciudadanos en lista nominal.
    area_km2:
        Superficie de la sección en km².
    centroid_lat / centroid_lon:
        Coordenadas del centroide.
    participacion_pct:
        votos_totales / lista_nominal × 100. None si lista_nominal = 0.
    densidad_electoral:
        lista_nominal / area_km2. None si area_km2 = 0.
    votos_nulos_pct:
        votos_nulos / votos_totales × 100. None si votos_totales = 0.
    cobertura_representantes_pct:
        casillas_cubiertas / casillas_totales × 100. None si casillas_totales = 0.
    indice_competitividad:
        1 − (1er_lugar − 2do_lugar) / votos_validos.
        Entre 0 (no competido) y 1 (empate perfecto).
        None si votos_validos = 0 o no hay datos de partidos.
    tiene_geometria:
        True si la sección tiene polígono cargado.
    join_completo:
        True si tanto la geometría como los datos tabulares estaban presentes.
    """

    clave_completa: str
    clave_seccion: int
    entidad_id: int
    municipio_id: int
    distrito_local_id: int
    nombre_municipio: str
    lista_nominal: int = 0
    area_km2: float = 0.0
    centroid_lat: float = 0.0
    centroid_lon: float = 0.0
    # --- Indicadores ---
    participacion_pct: Optional[float] = None          # votos_emitidos / lista_nominal × 100
    densidad_electoral: Optional[float] = None         # lista_nominal / area_km2
    votos_nulos_pct: Optional[float] = None            # votos_nulos / votos_emitidos × 100
    cobertura_representantes_pct: Optional[float] = None
    pct_partidos: Dict[str, float] = field(default_factory=dict)  # partido → votos/votos_validos × 100
    margen: Optional[float] = None                     # %_ganador − %_segundo_lugar (pp)
    partido_ganador: Optional[str] = None
    tiene_geometria: bool = False
    join_completo: bool = False

    def to_dict(self) -> dict:
        """Serializa a diccionario para exportación."""
        return {
            "clave_completa": self.clave_completa,
            "clave_seccion": self.clave_seccion,
            "entidad_id": self.entidad_id,
            "municipio_id": self.municipio_id,
            "distrito_local_id": self.distrito_local_id,
            "nombre_municipio": self.nombre_municipio,
            "lista_nominal": self.lista_nominal,
            "area_km2": self.area_km2,
            "centroid_lat": self.centroid_lat,
            "centroid_lon": self.centroid_lon,
            "participacion_pct": round(self.participacion_pct, 2) if self.participacion_pct is not None else None,
            "densidad_electoral": round(self.densidad_electoral, 2) if self.densidad_electoral is not None else None,
            "votos_nulos_pct": round(self.votos_nulos_pct, 2) if self.votos_nulos_pct is not None else None,
            "cobertura_representantes_pct": round(self.cobertura_representantes_pct, 2) if self.cobertura_representantes_pct is not None else None,
            "pct_partidos": {k: round(v, 2) for k, v in self.pct_partidos.items()},
            "margen": round(self.margen, 2) if self.margen is not None else None,
            "partido_ganador": self.partido_ganador,
            "tiene_geometria": self.tiene_geometria,
            "join_completo": self.join_completo,
        }
