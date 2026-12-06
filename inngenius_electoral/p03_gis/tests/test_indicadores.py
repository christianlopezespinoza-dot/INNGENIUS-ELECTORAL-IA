"""Tests del calculador de indicadores y motor de join — P03 GIS.

Fórmulas verificadas:
  participacion_pct  = votos_emitidos / lista_nominal × 100
  pct_partido        = votos_partido / votos_validos × 100
  margen             = %_ganador − %_segundo_lugar  (pp)
"""

import pytest
from inngenius_electoral.p03_gis.models.seccion import SeccionGeo
from inngenius_electoral.p03_gis.models.indicadores import DatoElectoral, IndicadoresSeccion
from inngenius_electoral.p03_gis.models.resultado_partido import ResultadoPartido
from inngenius_electoral.p03_gis.join.indicadores_calc import calcular_indicadores
from inngenius_electoral.p03_gis.join.gis_join import GisJoin, TipoJoin, JoinReport

POLY = "POLYGON ((-93.12 16.752, -93.115 16.752, -93.115 16.756, -93.12 16.756, -93.12 16.752))"
CLAVE = "07031011001"


def _geo(clave_seccion=1001, lista_nominal=2850):
    return SeccionGeo(
        clave_seccion=clave_seccion,
        entidad_id=7, municipio_id=101,
        distrito_local_id=3, distrito_federal_id=2,
        nombre_municipio="Tuxtla Gutiérrez",
        lista_nominal=lista_nominal, fuente="TEST",
        geometry_wkt=POLY, area_km2=0.25,
        centroid_lat=16.754, centroid_lon=-93.1175,
    )


def _tab(clave=CLAVE, ln=2850, emitidos=1900, validos=1800,
         nulos=100, casillas_tot=4, casillas_cub=4):
    return DatoElectoral(
        clave_completa=clave,
        lista_nominal=ln,
        votos_emitidos=emitidos,
        votos_validos=validos,
        votos_nulos=nulos,
        casillas_totales=casillas_tot,
        casillas_cubiertas=casillas_cub,
        fuente="TEST",
    )


def _partidos(clave=CLAVE, votos=(900, 700, 200)):
    nombres = ["MORENA", "PAN", "PRI"]
    return [
        ResultadoPartido(clave_completa=clave, partido=nombres[i], votos=v)
        for i, v in enumerate(votos)
    ]


# --- DatoElectoral ---

def test_dato_electoral_clave_invalida():
    with pytest.raises(ValueError):
        DatoElectoral(clave_completa="123")


def test_dato_electoral_clave_no_numerica():
    with pytest.raises(ValueError):
        DatoElectoral(clave_completa="ABCDE123456")


def test_dato_electoral_votos_negativos():
    with pytest.raises(ValueError):
        DatoElectoral(clave_completa=CLAVE, votos_emitidos=-1)


# --- ResultadoPartido ---

def test_resultado_partido_valido():
    rp = ResultadoPartido(clave_completa=CLAVE, partido="MORENA", votos=900)
    assert rp.votos == 900


def test_resultado_partido_votos_negativos():
    with pytest.raises(ValueError):
        ResultadoPartido(clave_completa=CLAVE, partido="PAN", votos=-1)


def test_resultado_partido_clave_corta():
    with pytest.raises(ValueError):
        ResultadoPartido(clave_completa="123", partido="PAN", votos=100)


# --- Participación: votos_emitidos / lista_nominal × 100 ---

def test_participacion_formula_exacta():
    """participacion_pct = votos_emitidos / lista_nominal × 100."""
    ind = calcular_indicadores(CLAVE, _geo(lista_nominal=2850), _tab(ln=2850, emitidos=1900))
    esperado = 1900 / 2850 * 100
    assert abs(ind.participacion_pct - esperado) < 0.001


def test_participacion_none_sin_datos_tabulares():
    ind = calcular_indicadores(CLAVE, _geo(), None)
    assert ind.participacion_pct is None


def test_participacion_none_lista_nominal_cero():
    ind = calcular_indicadores(CLAVE, _geo(lista_nominal=0), _tab(ln=0, emitidos=100))
    assert ind.participacion_pct is None


def test_participacion_puede_superar_100():
    """participacion_pct no se topa — votos > lista_nominal es un hallazgo de auditoría."""
    ind = calcular_indicadores(CLAVE, _geo(lista_nominal=100), _tab(ln=100, emitidos=110))
    assert ind.participacion_pct > 100.0


# --- % por partido: votos_partido / votos_validos × 100 ---

def test_pct_partidos_formula_exacta():
    """pct_partido = votos_partido / votos_validos × 100."""
    # votos: MORENA=900, PAN=700, PRI=200 — total válidos=1800
    ind = calcular_indicadores(CLAVE, _geo(), _tab(validos=1800), _partidos())
    assert abs(ind.pct_partidos["MORENA"] - (900 / 1800 * 100)) < 0.001
    assert abs(ind.pct_partidos["PAN"]    - (700 / 1800 * 100)) < 0.001
    assert abs(ind.pct_partidos["PRI"]    - (200 / 1800 * 100)) < 0.001


def test_pct_partidos_suma_100():
    """La suma de % de todos los partidos es 100% (si votos = votos_validos)."""
    ind = calcular_indicadores(CLAVE, _geo(), _tab(validos=1800), _partidos())
    assert abs(sum(ind.pct_partidos.values()) - 100.0) < 0.01


def test_pct_partidos_vacio_sin_datos():
    """Sin partidos, pct_partidos es un dict vacío."""
    ind = calcular_indicadores(CLAVE, _geo(), _tab())
    assert ind.pct_partidos == {}


def test_pct_partidos_vacio_sin_votos_validos():
    """Sin votos válidos, pct_partidos es un dict vacío."""
    ind = calcular_indicadores(CLAVE, _geo(), _tab(validos=0), _partidos())
    assert ind.pct_partidos == {}


# --- Margen: %_ganador − %_segundo_lugar ---

def test_margen_formula_exacta():
    """margen = %_ganador − %_segundo_lugar en puntos porcentuales."""
    # MORENA=900 (50%), PAN=700 (38.89%) sobre 1800 válidos
    ind = calcular_indicadores(CLAVE, _geo(), _tab(validos=1800), _partidos())
    pct_morena = 900 / 1800 * 100
    pct_pan    = 700 / 1800 * 100
    esperado   = pct_morena - pct_pan
    assert abs(ind.margen - esperado) < 0.001


def test_margen_empate_es_cero():
    """margen = 0 cuando dos partidos tienen exactamente los mismos votos."""
    partidos = [
        ResultadoPartido(CLAVE, "A", 900),
        ResultadoPartido(CLAVE, "B", 900),
    ]
    ind = calcular_indicadores(CLAVE, _geo(), _tab(validos=1800), partidos)
    assert ind.margen == 0.0


def test_margen_un_partido():
    """Un solo partido — margen es su propio % (100% de los votos válidos)."""
    partidos = [ResultadoPartido(CLAVE, "A", 1800)]
    ind = calcular_indicadores(CLAVE, _geo(), _tab(validos=1800), partidos)
    assert abs(ind.margen - 100.0) < 0.001


def test_partido_ganador_identificado():
    """partido_ganador contiene el partido con mayor % de votos válidos."""
    ind = calcular_indicadores(CLAVE, _geo(), _tab(validos=1800), _partidos())
    assert ind.partido_ganador == "MORENA"


def test_margen_none_sin_partidos():
    """Sin datos de partidos, margen es None."""
    ind = calcular_indicadores(CLAVE, _geo(), _tab())
    assert ind.margen is None


# --- Otros indicadores ---

def test_densidad_electoral():
    ind = calcular_indicadores(CLAVE, _geo(lista_nominal=2850), _tab())
    assert abs(ind.densidad_electoral - (2850 / 0.25)) < 0.01


def test_votos_nulos_pct_sobre_emitidos():
    """votos_nulos_pct = votos_nulos / votos_emitidos × 100."""
    ind = calcular_indicadores(CLAVE, _geo(), _tab(emitidos=1900, nulos=100))
    assert abs(ind.votos_nulos_pct - (100 / 1900 * 100)) < 0.001


def test_cobertura_completa():
    ind = calcular_indicadores(CLAVE, _geo(), _tab(casillas_tot=4, casillas_cub=4))
    assert ind.cobertura_representantes_pct == 100.0


def test_cobertura_parcial():
    ind = calcular_indicadores(CLAVE, _geo(), _tab(casillas_tot=4, casillas_cub=3))
    assert abs(ind.cobertura_representantes_pct - 75.0) < 0.01


def test_join_completo_flag():
    assert calcular_indicadores(CLAVE, _geo(), _tab()).join_completo
    assert not calcular_indicadores(CLAVE, _geo(), None).join_completo
    assert not calcular_indicadores(CLAVE, None, _tab()).join_completo


def test_to_dict_incluye_todos_los_indicadores():
    ind = calcular_indicadores(CLAVE, _geo(), _tab(), _partidos())
    d = ind.to_dict()
    for campo in ("participacion_pct", "densidad_electoral", "votos_nulos_pct",
                  "cobertura_representantes_pct", "pct_partidos",
                  "margen", "partido_ganador", "clave_completa", "join_completo"):
        assert campo in d, f"Falta campo: {campo}"


# --- GisJoin ---

def _secciones_geo():
    return [_geo(clave_seccion=1001), _geo(clave_seccion=1002), _geo(clave_seccion=1003)]


def _datos_tab():
    claves = ["07031011001", "07031011002", "07031011004"]
    return [_tab(clave=c) for c in claves]


def test_join_left_conserva_toda_la_geometria():
    report = GisJoin(TipoJoin.LEFT).join(_secciones_geo(), _datos_tab())
    assert len(report.resultados) == 3


def test_join_inner_solo_matches():
    report = GisJoin(TipoJoin.INNER).join(_secciones_geo(), _datos_tab())
    assert len(report.resultados) == 2


def test_join_outer_union_completa():
    report = GisJoin(TipoJoin.OUTER).join(_secciones_geo(), _datos_tab())
    assert len(report.resultados) == 4


def test_join_right_solo_tabulares():
    report = GisJoin(TipoJoin.RIGHT).join(_secciones_geo(), _datos_tab())
    assert len(report.resultados) == 3


def test_join_report_conteos():
    report = GisJoin(TipoJoin.OUTER).join(_secciones_geo(), _datos_tab())
    assert report.matches == 2
    assert report.solo_geo == 1
    assert report.solo_tabular == 1


def test_join_cobertura_tabular():
    report = GisJoin().join(_secciones_geo(), _datos_tab())
    assert abs(report.tasa_cobertura_tabular - (2 / 3 * 100)) < 0.01


def test_join_sin_datos_tabulares():
    report = GisJoin(TipoJoin.LEFT).join(_secciones_geo(), [])
    assert all(r.participacion_pct is None for r in report.resultados)


def test_join_con_partidos_calcula_margen():
    partidos = _partidos(clave="07031011001")
    report = GisJoin(TipoJoin.INNER).join(_secciones_geo(), _datos_tab(), partidos)
    sec = next(r for r in report.resultados if r.clave_seccion == 1001)
    assert sec.margen is not None


def test_join_resumen_legible():
    report = GisJoin().join(_secciones_geo(), _datos_tab())
    assert "matches" in report.resumen()
