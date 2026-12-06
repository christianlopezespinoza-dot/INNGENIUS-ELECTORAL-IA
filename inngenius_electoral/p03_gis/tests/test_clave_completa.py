"""Tests de clave_completa — llave de join INE.

clave_completa = entidad(2) + distrito_local(2) + municipio(3) + seccion(4)
"""

import pytest
from inngenius_electoral.p03_gis.models.seccion import Seccion, SeccionGeo


def _sec(entidad=7, distrito=3, municipio=101, seccion=1001):
    """Fábrica de Seccion para pruebas."""
    return Seccion(
        clave_seccion=seccion,
        entidad_id=entidad,
        municipio_id=municipio,
        distrito_local_id=distrito,
        distrito_federal_id=2,
        nombre_municipio="Tuxtla Gutiérrez",
    )


def test_clave_completa_tuxtla():
    """Tuxtla: entidad=7, distrito=3, municipio=101, seccion=1001 → '0703101' + '1001'."""
    s = _sec(entidad=7, distrito=3, municipio=101, seccion=1001)
    assert s.clave_completa == "07031011001"


def test_clave_completa_longitud_11():
    """clave_completa siempre tiene exactamente 11 dígitos."""
    s = _sec(entidad=7, distrito=1, municipio=1, seccion=1)
    assert len(s.clave_completa) == 11


def test_clave_completa_entidad_con_cero():
    """Entidad de un dígito se rellena con cero a la izquierda."""
    s = _sec(entidad=7)
    assert s.clave_completa[:2] == "07"


def test_clave_completa_municipio_tres_digitos():
    """Municipio siempre ocupa 3 posiciones."""
    s = _sec(municipio=1)
    assert s.clave_completa[4:7] == "001"


def test_clave_completa_seccion_cuatro_digitos():
    """Sección siempre ocupa 4 posiciones."""
    s = _sec(seccion=5)
    assert s.clave_completa[7:] == "0005"


def test_clave_completa_secciones_distintas_son_distintas():
    """Dos secciones distintas producen claves distintas."""
    s1 = _sec(seccion=1001)
    s2 = _sec(seccion=1002)
    assert s1.clave_completa != s2.clave_completa


def test_clave_completa_municipios_distintos_son_distintos():
    """Dos municipios distintos producen claves distintas."""
    s1 = _sec(municipio=101)
    s2 = _sec(municipio=102)
    assert s1.clave_completa != s2.clave_completa


def test_clave_completa_en_to_dict():
    """to_dict incluye clave_completa."""
    s = _sec()
    d = s.to_dict()
    assert "clave_completa" in d
    assert d["clave_completa"] == s.clave_completa


def test_clave_completa_seccion_geo():
    """SeccionGeo hereda clave_completa correctamente."""
    sg = SeccionGeo(
        clave_seccion=1001, entidad_id=7, municipio_id=101,
        distrito_local_id=3, distrito_federal_id=2,
        nombre_municipio="Tuxtla",
    )
    assert sg.clave_completa == "07031011001"
    assert len(sg.clave_completa) == 11


def test_clave_completa_es_numerica():
    """clave_completa solo contiene dígitos."""
    s = _sec()
    assert s.clave_completa.isdigit()


def test_clave_completa_chiapas_san_cristobal():
    """San Cristóbal: entidad=7, distrito=1, municipio=102, seccion=2001."""
    s = _sec(entidad=7, distrito=1, municipio=102, seccion=2001)
    assert s.clave_completa == "07011022001"
