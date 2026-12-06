"""Tests del validador geoespacial — P03 GIS."""

import pytest
from inngenius_electoral.p03_gis.models.seccion import SeccionGeo, EstadoVigencia
from inngenius_electoral.p03_gis.validators.geo_validator import GeoValidator


POLY_TUXTLA = "POLYGON ((-93.12 16.752, -93.115 16.752, -93.115 16.756, -93.12 16.756, -93.12 16.752))"
POLY_FUERA = "POLYGON ((0.0 0.0, 1.0 0.0, 1.0 1.0, 0.0 1.0, 0.0 0.0))"


def _make_sec(clave=1001, entidad=7, municipio=101, ln=2000, wkt=POLY_TUXTLA,
              vigencia=EstadoVigencia.VIGENTE):
    """Fábrica de SeccionGeo para pruebas."""
    return SeccionGeo(
        clave_seccion=clave,
        entidad_id=entidad,
        municipio_id=municipio,
        distrito_local_id=3,
        distrito_federal_id=2,
        nombre_municipio="Tuxtla Gutiérrez",
        lista_nominal=ln,
        vigencia=vigencia,
        fuente="TEST",
        geometry_wkt=wkt,
    )


def test_seccion_valida_pasa():
    """Una sección correcta pasa la validación sin issues."""
    validator = GeoValidator()
    result = validator.validate([_make_sec()])
    assert result.paso
    assert result.con_errores == 0


def test_entidad_incorrecta_error():
    """entidad_id != 7 genera SEC-001 ERROR."""
    validator = GeoValidator()
    result = validator.validate([_make_sec(entidad=9)])
    assert not result.paso
    codes = [i.code for i in result.issues]
    assert "SEC-001" in codes


def test_duplicado_error():
    """Dos secciones con la misma clave generan SEC-002 ERROR."""
    validator = GeoValidator()
    result = validator.validate([_make_sec(clave=1001), _make_sec(clave=1001)])
    assert not result.paso
    assert any(i.code == "SEC-002" for i in result.issues)


def test_lista_nominal_cero_warning():
    """Lista nominal = 0 en sección vigente genera SEC-003 WARNING."""
    validator = GeoValidator()
    result = validator.validate([_make_sec(ln=0)])
    assert any(i.code == "SEC-003" for i in result.issues)


def test_municipio_cero_error():
    """municipio_id = 0 genera SEC-004 ERROR."""
    validator = GeoValidator()
    result = validator.validate([_make_sec(municipio=0)])
    codes = [i.code for i in result.issues]
    assert "SEC-004" in codes


def test_geometria_fuera_de_chiapas_warning():
    """Geometría fuera del bbox de Chiapas genera GEO-003 WARNING."""
    validator = GeoValidator()
    result = validator.validate([_make_sec(wkt=POLY_FUERA)])
    assert any(i.code == "GEO-003" for i in result.issues)


def test_geometria_invalida_wkt():
    """WKT no parseable genera GEO-001 ERROR."""
    validator = GeoValidator()
    result = validator.validate([_make_sec(wkt="ESTO NO ES WKT")])
    assert any(i.code == "GEO-001" for i in result.issues)


def test_seccion_sin_geometria_pasa_geo_checks():
    """Sección sin geometría no genera issues GEO-*."""
    validator = GeoValidator()
    s = _make_sec(wkt="")
    result = validator.validate([s])
    geo_issues = [i for i in result.issues if i.code.startswith("GEO")]
    assert len(geo_issues) == 0


def test_multiple_secciones_resumen():
    """Tres secciones: una válida, una con error, una con warning."""
    validator = GeoValidator()
    s_valid = _make_sec(clave=1001)
    s_error = _make_sec(clave=1002, entidad=9)
    s_warn = _make_sec(clave=1003, ln=0)
    result = validator.validate([s_valid, s_error, s_warn])
    assert result.total_secciones == 3
    assert result.con_errores >= 1
    resumen = result.resumen()
    assert "secciones" in resumen


def test_resultado_errores_filtra_correctamente():
    """errores() devuelve solo issues de tipo ERROR."""
    validator = GeoValidator()
    result = validator.validate([_make_sec(entidad=9), _make_sec(clave=2001, ln=0)])
    errores = result.errores()
    assert all(i.severity.value == "ERROR" for i in errores)
