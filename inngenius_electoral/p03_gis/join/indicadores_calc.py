"""Calculador de indicadores electorales por sección.

Recibe los datos del join (geo + tabular + partidos) y devuelve
un IndicadoresSeccion con todos los indicadores calculados.
"""

from typing import List, Optional

from ..models.seccion import SeccionGeo
from ..models.indicadores import DatoElectoral, IndicadoresSeccion
from ..models.resultado_partido import ResultadoPartido


def calcular_indicadores(
    clave_completa: str,
    geo: Optional[SeccionGeo],
    tab: Optional[DatoElectoral],
    partidos: Optional[List[ResultadoPartido]] = None,
) -> IndicadoresSeccion:
    """Calcula todos los indicadores electorales para una sección.

    Parameters
    ----------
    clave_completa:
        Clave compuesta INE que identifica la sección.
    geo:
        SeccionGeo con geometría y datos administrativos. Puede ser None.
    tab:
        DatoElectoral con datos tabulares del proceso electoral. Puede ser None.
    partidos:
        Lista de ResultadoPartido para calcular competitividad. Puede ser None.

    Returns
    -------
    IndicadoresSeccion:
        Indicadores calculados. Los campos sin fuente de datos quedan en None.

    Indicadores
    -----------
    participacion_pct    = votos_totales / lista_nominal × 100
    densidad_electoral   = lista_nominal / area_km2
    votos_nulos_pct      = votos_nulos / votos_totales × 100
    cobertura_pct        = casillas_cubiertas / casillas_totales × 100
    indice_competitividad= 1 − (1er − 2do) / votos_validos  ∈ [0, 1]
    """
    # Extraer campos de la capa geoespacial
    if geo:
        clave_seccion = geo.clave_seccion
        entidad_id = geo.entidad_id
        municipio_id = geo.municipio_id
        distrito_local_id = geo.distrito_local_id
        nombre_municipio = geo.nombre_municipio
        lista_nominal_geo = geo.lista_nominal
        area_km2 = geo.area_km2
        centroid_lat = geo.centroid_lat
        centroid_lon = geo.centroid_lon
        tiene_geometria = geo.tiene_geometria()
    else:
        # Sin geometría: derivar campos desde clave_completa
        clave_seccion = int(clave_completa[7:])
        entidad_id = int(clave_completa[:2])
        municipio_id = int(clave_completa[4:7])
        distrito_local_id = int(clave_completa[2:4])
        nombre_municipio = ""
        lista_nominal_geo = 0
        area_km2 = 0.0
        centroid_lat = 0.0
        centroid_lon = 0.0
        tiene_geometria = False

    # Lista nominal: preferir dato tabular si está disponible
    lista_nominal = tab.lista_nominal if tab and tab.lista_nominal > 0 else lista_nominal_geo
    join_completo = geo is not None and tab is not None

    # --- Indicador: participación ---
    participacion_pct: Optional[float] = None
    if tab and lista_nominal > 0:
        participacion_pct = min(tab.votos_totales / lista_nominal * 100, 100.0)

    # --- Indicador: densidad electoral ---
    densidad_electoral: Optional[float] = None
    if lista_nominal > 0 and area_km2 > 0:
        densidad_electoral = lista_nominal / area_km2

    # --- Indicador: votos nulos % ---
    votos_nulos_pct: Optional[float] = None
    if tab and tab.votos_totales > 0:
        votos_nulos_pct = tab.votos_nulos / tab.votos_totales * 100

    # --- Indicador: cobertura de representantes ---
    cobertura_pct: Optional[float] = None
    if tab and tab.casillas_totales > 0:
        cobertura_pct = min(tab.casillas_cubiertas / tab.casillas_totales * 100, 100.0)

    # --- Indicador: índice de competitividad ---
    competitividad: Optional[float] = None
    if partidos and tab and tab.votos_validos > 0:
        votos_ordenados = sorted(
            [p.votos for p in partidos], reverse=True
        )
        if len(votos_ordenados) >= 2:
            primero = votos_ordenados[0]
            segundo = votos_ordenados[1]
            margen = (primero - segundo) / tab.votos_validos
            competitividad = round(max(0.0, min(1.0, 1.0 - margen)), 4)
        elif len(votos_ordenados) == 1:
            # Un solo partido — competitividad mínima
            competitividad = 0.0

    return IndicadoresSeccion(
        clave_completa=clave_completa,
        clave_seccion=clave_seccion,
        entidad_id=entidad_id,
        municipio_id=municipio_id,
        distrito_local_id=distrito_local_id,
        nombre_municipio=nombre_municipio,
        lista_nominal=lista_nominal,
        area_km2=area_km2,
        centroid_lat=centroid_lat,
        centroid_lon=centroid_lon,
        participacion_pct=participacion_pct,
        densidad_electoral=densidad_electoral,
        votos_nulos_pct=votos_nulos_pct,
        cobertura_representantes_pct=cobertura_pct,
        indice_competitividad=competitividad,
        tiene_geometria=tiene_geometria,
        join_completo=join_completo,
    )
