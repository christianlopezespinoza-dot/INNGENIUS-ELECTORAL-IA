"""Tests de exportadores — P03 GIS."""

import json
import sqlite3
import pytest
from pathlib import Path

from inngenius_electoral.p03_gis.models.seccion import Seccion, SeccionGeo, EstadoVigencia
from inngenius_electoral.p03_gis.exporters.sqlite_exporter import SqliteExporter
from inngenius_electoral.p03_gis.exporters.geojson_exporter import GeoJsonExporter

POLY = "POLYGON ((-93.12 16.752, -93.115 16.752, -93.115 16.756, -93.12 16.756, -93.12 16.752))"


def _make_seccion_geo(clave: int) -> SeccionGeo:
    """Fábrica de SeccionGeo para pruebas."""
    return SeccionGeo(
        clave_seccion=clave,
        entidad_id=7,
        municipio_id=101,
        distrito_local_id=3,
        distrito_federal_id=2,
        nombre_municipio="Tuxtla Gutiérrez",
        lista_nominal=2000 + clave,
        fuente="TEST",
        geometry_wkt=POLY,
        area_km2=0.25,
        centroid_lat=16.754,
        centroid_lon=-93.1175,
    )


def _make_seccion(clave: int) -> Seccion:
    """Fábrica de Seccion sin geometría para pruebas."""
    return Seccion(
        clave_seccion=clave,
        entidad_id=7,
        municipio_id=101,
        distrito_local_id=3,
        distrito_federal_id=2,
        nombre_municipio="Tuxtla Gutiérrez",
        lista_nominal=1500,
        fuente="TEST",
    )


# --- SQLite Exporter ---

def test_sqlite_crea_db(tmp_path):
    """SqliteExporter crea el archivo de base de datos."""
    db = tmp_path / "test.db"
    exporter = SqliteExporter(str(db))
    assert db.exists()


def test_sqlite_inserta_secciones(tmp_path):
    """export() inserta el número correcto de secciones."""
    db = tmp_path / "test.db"
    exporter = SqliteExporter(str(db))
    secciones = [_make_seccion_geo(i) for i in range(1001, 1006)]
    n = exporter.export(secciones, fuente_nombre="TEST_FUENTE")
    assert n == 5
    assert exporter.count() == 5


def test_sqlite_upsert(tmp_path):
    """Insertar la misma sección dos veces no duplica filas."""
    db = tmp_path / "test.db"
    exporter = SqliteExporter(str(db))
    s = _make_seccion_geo(1001)
    exporter.export([s], fuente_nombre="F1")
    exporter.export([s], fuente_nombre="F2")
    assert exporter.count() == 1


def test_sqlite_get_by_municipio(tmp_path):
    """get_by_municipio devuelve secciones del municipio correcto."""
    db = tmp_path / "test.db"
    exporter = SqliteExporter(str(db))
    secciones = [_make_seccion_geo(i) for i in range(1001, 1004)]
    exporter.export(secciones, fuente_nombre="TEST")
    rows = exporter.get_by_municipio(101)
    assert len(rows) == 3
    assert all(r["municipio_id"] == 101 for r in rows)


def test_sqlite_seccion_sin_geo(tmp_path):
    """export() funciona también con Seccion sin geometría."""
    db = tmp_path / "test.db"
    exporter = SqliteExporter(str(db))
    s = _make_seccion(2001)
    n = exporter.export([s], fuente_nombre="CSV_TEST")
    assert n == 1
    assert exporter.count() == 1


def test_sqlite_fuente_registrada(tmp_path):
    """La fuente se registra en la tabla fuentes_datos."""
    db = tmp_path / "test.db"
    exporter = SqliteExporter(str(db))
    exporter.export([_make_seccion_geo(1001)], fuente_nombre="INE_2024", hash_archivo="abc123")
    conn = sqlite3.connect(str(db))
    row = conn.execute("SELECT * FROM fuentes_datos WHERE nombre='INE_2024'").fetchone()
    conn.close()
    assert row is not None
    assert row[4] == "abc123"  # hash_archivo


# --- GeoJSON Exporter ---

def test_geojson_exporta_archivo(tmp_path):
    """export() crea el archivo GeoJSON."""
    out = tmp_path / "out.geojson"
    exporter = GeoJsonExporter()
    secciones = [_make_seccion_geo(i) for i in range(1001, 1004)]
    n = exporter.export(secciones, str(out))
    assert out.exists()
    assert n == 3


def test_geojson_estructura_valida(tmp_path):
    """El GeoJSON exportado es una FeatureCollection válida."""
    out = tmp_path / "out.geojson"
    exporter = GeoJsonExporter()
    secciones = [_make_seccion_geo(1001)]
    exporter.export(secciones, str(out))
    with open(out) as f:
        data = json.load(f)
    assert data["type"] == "FeatureCollection"
    assert len(data["features"]) == 1
    assert data["features"][0]["type"] == "Feature"


def test_geojson_sin_geometria_no_exporta(tmp_path):
    """Secciones sin geometría no generan features en el GeoJSON."""
    out = tmp_path / "out.geojson"
    exporter = GeoJsonExporter()
    s = _make_seccion(9001)  # Seccion sin geo
    n = exporter.export([s], str(out))
    assert n == 0


def test_geojson_metadata_presente(tmp_path):
    """El GeoJSON exportado contiene metadata de INNGENIUS."""
    out = tmp_path / "out.geojson"
    exporter = GeoJsonExporter()
    exporter.export([_make_seccion_geo(1001)], str(out))
    with open(out) as f:
        data = json.load(f)
    assert "metadata" in data
    assert "INNGENIUS" in data["metadata"]["fuente"]
