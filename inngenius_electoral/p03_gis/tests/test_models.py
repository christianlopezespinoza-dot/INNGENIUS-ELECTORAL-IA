"""Tests de modelos de datos electorales — P03 GIS."""

import pytest
from datetime import date
from inngenius_electoral.p03_gis.models.seccion import Seccion, SeccionGeo, EstadoVigencia
from inngenius_electoral.p03_gis.models.distrito import Distrito, TipoDistrito
from inngenius_electoral.p03_gis.models.casilla import Casilla, TipoCasilla


# --- Seccion ---

def test_seccion_crea_correctamente():
    """Una sección válida se crea sin excepciones."""
    s = Seccion(
        clave_seccion=1001,
        entidad_id=7,
        municipio_id=101,
        distrito_local_id=3,
        distrito_federal_id=2,
        nombre_municipio="Tuxtla Gutiérrez",
        lista_nominal=2850,
    )
    assert s.clave_seccion == 1001
    assert s.esta_vigente


def test_seccion_clave_negativa_falla():
    """clave_seccion negativa o cero lanza ValueError."""
    with pytest.raises(ValueError):
        Seccion(clave_seccion=0, entidad_id=7, municipio_id=101,
                distrito_local_id=1, distrito_federal_id=1, nombre_municipio="X")


def test_seccion_entidad_fuera_de_rango():
    """entidad_id fuera del rango 1-32 lanza ValueError."""
    with pytest.raises(ValueError):
        Seccion(clave_seccion=1, entidad_id=33, municipio_id=1,
                distrito_local_id=1, distrito_federal_id=1, nombre_municipio="X")


def test_seccion_lista_nominal_negativa_falla():
    """lista_nominal negativa lanza ValueError."""
    with pytest.raises(ValueError):
        Seccion(clave_seccion=1, entidad_id=7, municipio_id=1,
                distrito_local_id=1, distrito_federal_id=1,
                nombre_municipio="X", lista_nominal=-1)


def test_seccion_fechas_invalidas():
    """fecha_fin anterior a fecha_inicio lanza ValueError."""
    with pytest.raises(ValueError):
        Seccion(clave_seccion=1, entidad_id=7, municipio_id=1,
                distrito_local_id=1, distrito_federal_id=1, nombre_municipio="X",
                fecha_inicio=date(2024, 1, 1), fecha_fin=date(2023, 1, 1))


def test_seccion_to_dict():
    """to_dict devuelve todos los campos esperados."""
    s = Seccion(clave_seccion=1001, entidad_id=7, municipio_id=101,
                distrito_local_id=3, distrito_federal_id=2,
                nombre_municipio="Tuxtla Gutiérrez", lista_nominal=2850)
    d = s.to_dict()
    assert d["clave_seccion"] == 1001
    assert d["vigencia"] == "VIGENTE"
    assert d["lista_nominal"] == 2850


def test_seccion_suprimida_no_esta_vigente():
    """Una sección suprimida devuelve False en esta_vigente."""
    s = Seccion(clave_seccion=999, entidad_id=7, municipio_id=1,
                distrito_local_id=1, distrito_federal_id=1,
                nombre_municipio="X", vigencia=EstadoVigencia.SUPRIMIDA)
    assert not s.esta_vigente


# --- SeccionGeo ---

def test_seccion_geo_sin_geometria():
    """SeccionGeo sin WKT no tiene geometría."""
    sg = SeccionGeo(clave_seccion=1001, entidad_id=7, municipio_id=101,
                    distrito_local_id=3, distrito_federal_id=2,
                    nombre_municipio="Tuxtla Gutiérrez")
    assert not sg.tiene_geometria()


def test_seccion_geo_con_wkt():
    """SeccionGeo con WKT válido tiene geometría y campos geo."""
    sg = SeccionGeo(
        clave_seccion=1001, entidad_id=7, municipio_id=101,
        distrito_local_id=3, distrito_federal_id=2,
        nombre_municipio="Tuxtla Gutiérrez",
        geometry_wkt="POLYGON ((-93.12 16.752, -93.115 16.752, -93.115 16.756, -93.12 16.756, -93.12 16.752))",
        area_km2=0.25, centroid_lat=16.754, centroid_lon=-93.1175,
    )
    assert sg.tiene_geometria()
    d = sg.to_dict()
    assert "geometry_wkt" in d
    assert d["area_km2"] == 0.25


# --- Distrito ---

def test_distrito_crea_correctamente():
    """Un distrito válido se crea sin excepciones."""
    d = Distrito(clave_distrito=3, entidad_id=7, tipo=TipoDistrito.LOCAL,
                 cabecera="Tuxtla Gutiérrez")
    assert d.clave_distrito == 3
    assert d.tipo == TipoDistrito.LOCAL


def test_distrito_clave_cero_falla():
    """clave_distrito = 0 lanza ValueError."""
    with pytest.raises(ValueError):
        Distrito(clave_distrito=0, entidad_id=7, tipo=TipoDistrito.FEDERAL)


def test_distrito_to_dict():
    """to_dict devuelve tipo como string."""
    d = Distrito(clave_distrito=1, entidad_id=7, tipo=TipoDistrito.FEDERAL)
    assert d.to_dict()["tipo"] == "FEDERAL"


# --- Casilla ---

def test_casilla_crea_correctamente():
    """Una casilla válida se crea sin excepciones."""
    c = Casilla(id_casilla="07-101-1001-B-1", clave_seccion=1001,
                tipo=TipoCasilla.BASICA, numero=1,
                ubicacion="Escuela Primaria Benito Juárez")
    assert c.id_casilla == "07-101-1001-B-1"
    assert not c.tiene_coordenadas()


def test_casilla_con_coordenadas():
    """Casilla con lat/lon devuelve True en tiene_coordenadas."""
    c = Casilla(id_casilla="07-101-1001-B-1", clave_seccion=1001,
                tipo=TipoCasilla.BASICA, numero=1,
                lat=16.754, lon=-93.1175)
    assert c.tiene_coordenadas()


def test_casilla_seccion_cero_falla():
    """clave_seccion = 0 lanza ValueError."""
    with pytest.raises(ValueError):
        Casilla(id_casilla="X", clave_seccion=0, tipo=TipoCasilla.BASICA, numero=1)


def test_casilla_numero_cero_falla():
    """numero = 0 lanza ValueError."""
    with pytest.raises(ValueError):
        Casilla(id_casilla="X", clave_seccion=1001, tipo=TipoCasilla.BASICA, numero=0)
