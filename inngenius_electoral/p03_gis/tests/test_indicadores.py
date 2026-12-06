"""Tests del calculador de indicadores y motor de join — P03 GIS."""

import pytest
from inngenius_electoral.p03_gis.models.seccion import SeccionGeo
from inngenius_electoral.p03_gis.models.indicadores import DatoElectoral, IndicadoresSeccion
from inngenius_electoral.p03_gis.models.resultado_partido import ResultadoPartido
from inngenius_electoral.p03_gis.join.indicadores_calc import calcular_indicadores
from inngenius_electoral.p03_gis.join.gis_join import GisJoin, TipoJoin, JoinReport

POLY = "POLYGON ((-93.12 16.752, -93.115 16.752, -93.115 16.756, -93.12 16.756, -93.12 16.752))"
CLAVE = "07031011001"


def _geo(clave_seccion=1001, lista_nominal=2850):
    """Fábrica de SeccionGeo para pruebas."""
    return SeccionGeo(
        clave_seccion=clave_seccion,
        entidad_id=7,
        municipio_id=101,
        distrito_local_id=3,
        distrito_federal_id=2,
        nombre_municipio="Tuxtla Gutiérrez",
        lista_nominal=lista_nominal,
        fuente="TEST",
        geometry_wkt=POLY,
        area_km2=0.25,
        centroid_lat=16.754,
        centroid_lon=-93.1175,
    )


def _tab(clave=CLAVE, ln=2850, votos_tot=1900, votos_val=1800,
         nulos=100, casillas_tot=4, casillas_cub=4):
    """Fábrica de DatoElectoral para pruebas."""
    return DatoElectoral(
        clave_completa=clave,
        lista_nominal=ln,
        votos_totales=votos_tot,
        votos_validos=votos_val,
        votos_nulos=nulos,
        casillas_totales=casillas_tot,
        casillas_cubiertas=casillas_cub,
        fuente="TEST",
    )


def _partidos(clave=CLAVE, votos=(900, 700, 200)):
    """Fábrica de ResultadoPartido para pruebas."""
    nombres = ["MORENA", "PAN", "PRI"]
    return [
        ResultadoPartido(clave_completa=clave, partido=nombres[i], votos=v)
        for i, v in enumerate(votos)
    ]


# --- DatoElectoral ---

def test_dato_electoral_clave_invalida():
    """clave_completa con longitud distinta de 11 lanza ValueError."""
    with pytest.raises(ValueError):
        DatoElectoral(clave_completa="123")


def test_dato_electoral_clave_no_numerica():
    """clave_completa no numérica lanza ValueError."""
    with pytest.raises(ValueError):
        DatoElectoral(clave_completa="ABCDE123456")


def test_dato_electoral_votos_negativos():
    """Votos negativos lanzan ValueError."""
    with pytest.raises(ValueError):
        DatoElectoral(clave_completa=CLAVE, votos_totales=-1)


# --- ResultadoPartido ---

def test_resultado_partido_valido():
    """ResultadoPartido válido se crea sin errores."""
    rp = ResultadoPartido(clave_completa=CLAVE, partido="MORENA", votos=900)
    assert rp.votos == 900


def test_resultado_partido_votos_negativos():
    """Votos negativos lanzan ValueError."""
    with pytest.raises(ValueError):
        ResultadoPartido(clave_completa=CLAVE, partido="PAN", votos=-1)


def test_resultado_partido_clave_corta():
    """clave_completa de longitud incorrecta lanza ValueError."""
    with pytest.raises(ValueError):
        ResultadoPartido(clave_completa="123", partido="PAN", votos=100)


# --- calcular_indicadores ---

def test_participacion_correcta():
    """participacion_pct = votos_totales / lista_nominal × 100."""
    ind = calcular_indicadores(CLAVE, _geo(), _tab(votos_tot=1900, ln=2850))
    assert abs(ind.participacion_pct - (1900 / 2850 * 100)) < 0.01


def test_participacion_none_sin_datos():
    """Sin datos tabulares participacion_pct es None."""
    ind = calcular_indicadores(CLAVE, _geo(), None)
    assert ind.participacion_pct is None


def test_participacion_no_supera_100():
    """participacion_pct no supera 100 aunque votos > lista_nominal."""
    ind = calcular_indicadores(CLAVE, _geo(lista_nominal=100), _tab(votos_tot=200, ln=100))
    assert ind.participacion_pct <= 100.0


def test_densidad_electoral():
    """densidad_electoral = lista_nominal / area_km2."""
    ind = calcular_indicadores(CLAVE, _geo(lista_nominal=2850), _tab())
    assert abs(ind.densidad_electoral - (2850 / 0.25)) < 0.01


def test_densidad_none_sin_area():
    """densidad_electoral es None si area_km2 = 0."""
    geo = _geo()
    geo.area_km2 = 0.0
    ind = calcular_indicadores(CLAVE, geo, _tab())
    assert ind.densidad_electoral is None


def test_votos_nulos_pct():
    """votos_nulos_pct = votos_nulos / votos_totales × 100."""
    ind = calcular_indicadores(CLAVE, _geo(), _tab(votos_tot=1900, nulos=100))
    assert abs(ind.votos_nulos_pct - (100 / 1900 * 100)) < 0.01


def test_votos_nulos_none_sin_votos():
    """votos_nulos_pct es None si votos_totales = 0."""
    ind = calcular_indicadores(CLAVE, _geo(), _tab(votos_tot=0, nulos=0))
    assert ind.votos_nulos_pct is None


def test_cobertura_representantes_completa():
    """cobertura = 100% cuando casillas_cubiertas == casillas_totales."""
    ind = calcular_indicadores(CLAVE, _geo(), _tab(casillas_tot=4, casillas_cub=4))
    assert ind.cobertura_representantes_pct == 100.0


def test_cobertura_parcial():
    """cobertura = 75% cuando 3 de 4 casillas cubiertas."""
    ind = calcular_indicadores(CLAVE, _geo(), _tab(casillas_tot=4, casillas_cub=3))
    assert abs(ind.cobertura_representantes_pct - 75.0) < 0.01


def test_competitividad_empatada():
    """Empate perfecto → competitividad = 1.0."""
    partidos = [
        ResultadoPartido(CLAVE, "A", 900),
        ResultadoPartido(CLAVE, "B", 900),
    ]
    ind = calcular_indicadores(CLAVE, _geo(), _tab(votos_val=1800), partidos)
    assert ind.indice_competitividad == 1.0


def test_competitividad_minima():
    """Un solo partido con todos los votos → competitividad = 0.0."""
    partidos = [ResultadoPartido(CLAVE, "A", 1800)]
    ind = calcular_indicadores(CLAVE, _geo(), _tab(votos_val=1800), partidos)
    assert ind.indice_competitividad == 0.0


def test_competitividad_tres_partidos():
    """Tres partidos con distribución 900/700/200 sobre 1800 votos válidos."""
    ind = calcular_indicadores(CLAVE, _geo(), _tab(votos_val=1800), _partidos())
    # margen = (900-700)/1800 = 0.111 → competitividad = 0.889
    assert 0.88 < ind.indice_competitividad < 0.90


def test_join_completo_flag():
    """join_completo = True solo cuando hay geo Y datos tabulares."""
    ind_completo = calcular_indicadores(CLAVE, _geo(), _tab())
    ind_solo_geo = calcular_indicadores(CLAVE, _geo(), None)
    ind_solo_tab = calcular_indicadores(CLAVE, None, _tab())
    assert ind_completo.join_completo
    assert not ind_solo_geo.join_completo
    assert not ind_solo_tab.join_completo


def test_to_dict_incluye_todos_los_indicadores():
    """to_dict devuelve todos los campos de indicadores."""
    ind = calcular_indicadores(CLAVE, _geo(), _tab(), _partidos())
    d = ind.to_dict()
    for campo in ("participacion_pct", "densidad_electoral",
                  "votos_nulos_pct", "cobertura_representantes_pct",
                  "indice_competitividad", "clave_completa", "join_completo"):
        assert campo in d, f"Falta campo: {campo}"


# --- GisJoin ---

def _secciones_geo():
    return [_geo(clave_seccion=1001), _geo(clave_seccion=1002),
            _geo(clave_seccion=1003)]


def _datos_tab():
    claves = ["07031011001", "07031011002", "07031011004"]  # 1004 sin geo
    return [_tab(clave=c) for c in claves]


def test_join_left_conserva_toda_la_geometria():
    """JOIN LEFT produce un resultado por cada sección geoespacial."""
    join = GisJoin(TipoJoin.LEFT)
    report = join.join(_secciones_geo(), _datos_tab())
    assert len(report.resultados) == 3  # todas las geo


def test_join_inner_solo_matches():
    """JOIN INNER produce solo los matches entre ambas capas."""
    join = GisJoin(TipoJoin.INNER)
    report = join.join(_secciones_geo(), _datos_tab())
    assert len(report.resultados) == 2  # solo 1001 y 1002 coinciden


def test_join_outer_union_completa():
    """JOIN OUTER incluye todas las claves de ambas capas."""
    join = GisJoin(TipoJoin.OUTER)
    report = join.join(_secciones_geo(), _datos_tab())
    assert len(report.resultados) == 4  # 1001, 1002, 1003, 1004


def test_join_right_solo_tabulares():
    """JOIN RIGHT produce un resultado por cada fila tabular."""
    join = GisJoin(TipoJoin.RIGHT)
    report = join.join(_secciones_geo(), _datos_tab())
    assert len(report.resultados) == 3  # las 3 filas tabulares


def test_join_report_matches_contados():
    """JoinReport cuenta correctamente matches, solo_geo y solo_tabular."""
    join = GisJoin(TipoJoin.OUTER)
    report = join.join(_secciones_geo(), _datos_tab())
    assert report.matches == 2
    assert report.solo_geo == 1   # 1003 sin datos
    assert report.solo_tabular == 1  # 1004 sin geo


def test_join_cobertura_tabular():
    """tasa_cobertura_tabular = matches / total_geo × 100."""
    join = GisJoin()
    report = join.join(_secciones_geo(), _datos_tab())
    assert abs(report.tasa_cobertura_tabular - (2 / 3 * 100)) < 0.01


def test_join_sin_datos_tabulares():
    """Join con lista tabular vacía produce resultados sin indicadores."""
    join = GisJoin(TipoJoin.LEFT)
    report = join.join(_secciones_geo(), [])
    assert len(report.resultados) == 3
    assert all(r.participacion_pct is None for r in report.resultados)


def test_join_con_partidos():
    """Join con resultados por partido calcula competitividad."""
    join = GisJoin(TipoJoin.INNER)
    partidos = _partidos(clave="07031011001")
    report = join.join(_secciones_geo(), _datos_tab(), partidos)
    sec_1001 = next(r for r in report.resultados if r.clave_seccion == 1001)
    assert sec_1001.indice_competitividad is not None


def test_join_resumen_legible():
    """resumen() devuelve un string con información del join."""
    join = GisJoin()
    report = join.join(_secciones_geo(), _datos_tab())
    resumen = report.resumen()
    assert "matches" in resumen
    assert "cobertura" in resumen
