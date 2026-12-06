"""Calculador de indicadores electorales por sección.

Fórmulas oficiales INNGENIUS
-----------------------------
participacion_pct  = votos_emitidos / lista_nominal × 100
pct_partido        = votos_partido / votos_validos × 100
margen             = %_ganador − %_segundo_lugar  (puntos porcentuales)
"""

from typing import Dict, List, Optional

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
        Lista de ResultadoPartido para calcular pct_partidos y margen.

    Returns
    -------
    IndicadoresSeccion:
        Indicadores calculados. Los campos sin fuente quedan en None / {}.
    """
    # --- Extraer campos geoespaciales ---
    if geo:
        clave_seccion    = geo.clave_seccion
        entidad_id       = geo.entidad_id
        municipio_id     = geo.municipio_id
        distrito_local_id = geo.distrito_local_id
        nombre_municipio = geo.nombre_municipio
        lista_nominal_geo = geo.lista_nominal
        area_km2         = geo.area_km2
        centroid_lat     = geo.centroid_lat
        centroid_lon     = geo.centroid_lon
        tiene_geometria  = geo.tiene_geometria()
    else:
        clave_seccion    = int(clave_completa[7:])
        entidad_id       = int(clave_completa[:2])
        municipio_id     = int(clave_completa[4:7])
        distrito_local_id = int(clave_completa[2:4])
        nombre_municipio = ""
        lista_nominal_geo = 0
        area_km2         = 0.0
        centroid_lat     = 0.0
        centroid_lon     = 0.0
        tiene_geometria  = False

    # Lista nominal: preferir dato tabular (más actualizado)
    lista_nominal = tab.lista_nominal if tab and tab.lista_nominal > 0 else lista_nominal_geo
    join_completo = geo is not None and tab is not None

    # -----------------------------------------------------------------------
    # Indicador 1 — Participación
    # participacion_pct = votos_emitidos / lista_nominal × 100
    # -----------------------------------------------------------------------
    participacion_pct: Optional[float] = None
    if tab and lista_nominal > 0:
        participacion_pct = round(tab.votos_emitidos / lista_nominal * 100, 4)

    # -----------------------------------------------------------------------
    # Indicador 2 — Densidad electoral
    # densidad_electoral = lista_nominal / area_km2
    # -----------------------------------------------------------------------
    densidad_electoral: Optional[float] = None
    if lista_nominal > 0 and area_km2 > 0:
        densidad_electoral = round(lista_nominal / area_km2, 4)

    # -----------------------------------------------------------------------
    # Indicador 3 — Votos nulos %
    # votos_nulos_pct = votos_nulos / votos_emitidos × 100
    # -----------------------------------------------------------------------
    votos_nulos_pct: Optional[float] = None
    if tab and tab.votos_emitidos > 0:
        votos_nulos_pct = round(tab.votos_nulos / tab.votos_emitidos * 100, 4)

    # -----------------------------------------------------------------------
    # Indicador 4 — Cobertura de representantes
    # cobertura_pct = casillas_cubiertas / casillas_totales × 100
    # -----------------------------------------------------------------------
    cobertura_pct: Optional[float] = None
    if tab and tab.casillas_totales > 0:
        cobertura_pct = round(
            min(tab.casillas_cubiertas / tab.casillas_totales * 100, 100.0), 4
        )

    # -----------------------------------------------------------------------
    # Indicadores 5 y 6 — % por partido y margen
    # pct_partido = votos_partido / votos_validos × 100
    # margen      = %_ganador − %_segundo_lugar  (pp)
    # -----------------------------------------------------------------------
    pct_partidos: Dict[str, float] = {}
    margen: Optional[float] = None
    partido_ganador: Optional[str] = None

    if partidos and tab and tab.votos_validos > 0:
        # Calcular % de cada partido sobre votos válidos
        for rp in partidos:
            pct_partidos[rp.partido] = round(
                rp.votos / tab.votos_validos * 100, 4
            )

        # Ordenar por % descendente
        ordenados = sorted(pct_partidos.items(), key=lambda x: x[1], reverse=True)
        partido_ganador = ordenados[0][0]

        if len(ordenados) >= 2:
            # margen = %_ganador − %_segundo_lugar
            margen = round(ordenados[0][1] - ordenados[1][1], 4)
        else:
            # Un solo partido — margen es su propio porcentaje
            margen = round(ordenados[0][1], 4)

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
        pct_partidos=pct_partidos,
        margen=margen,
        partido_ganador=partido_ganador,
        tiene_geometria=tiene_geometria,
        join_completo=join_completo,
    )
