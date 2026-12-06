"""Tests de cargadores de datos geoespaciales — P03 GIS."""

import json
import pytest
from pathlib import Path

from inngenius_electoral.p03_gis.loaders.csv_loader import CsvSeccionLoader
from inngenius_electoral.p03_gis.loaders.geojson_loader import GeoJsonLoader
from inngenius_electoral.p03_gis.models.seccion import EstadoVigencia

DATA_DIR = Path(__file__).parent.parent / "data" / "raw"


# --- CSV Loader ---

def test_csv_carga_muestra():
    """El CSV de muestra carga 10 secciones correctamente."""
    loader = CsvSeccionLoader(fuente="TEST_CSV")
    secciones = loader.load(str(DATA_DIR / "secciones_chiapas_muestra.csv"))
    assert len(secciones) == 10


def test_csv_entidad_correcta():
    """Todas las secciones cargadas pertenecen a Chiapas (entidad_id=7)."""
    loader = CsvSeccionLoader()
    secciones = loader.load(str(DATA_DIR / "secciones_chiapas_muestra.csv"))
    assert all(s.entidad_id == 7 for s in secciones)


def test_csv_tuxtla_municipio():
    """Las primeras 5 secciones pertenecen a Tuxtla Gutiérrez (municipio_id=101)."""
    loader = CsvSeccionLoader()
    secciones = loader.load(str(DATA_DIR / "secciones_chiapas_muestra.csv"))
    tuxtla = [s for s in secciones if s.municipio_id == 101]
    assert len(tuxtla) == 5


def test_csv_lista_nominal_positiva():
    """Todas las secciones de muestra tienen lista nominal > 0."""
    loader = CsvSeccionLoader()
    secciones = loader.load(str(DATA_DIR / "secciones_chiapas_muestra.csv"))
    assert all(s.lista_nominal > 0 for s in secciones)


def test_csv_archivo_no_existe():
    """FileNotFoundError si el archivo no existe."""
    loader = CsvSeccionLoader()
    with pytest.raises(FileNotFoundError):
        loader.load("/no/existe/archivo.csv")


def test_csv_sin_columnas_requeridas(tmp_path):
    """ValueError si faltan columnas requeridas."""
    p = tmp_path / "bad.csv"
    p.write_text("ALGO,OTRO\n1,2\n")
    loader = CsvSeccionLoader()
    with pytest.raises(ValueError, match="Columnas requeridas"):
        loader.load(str(p))


def test_csv_fuente_registrada():
    """La fuente especificada se registra en cada sección."""
    loader = CsvSeccionLoader(fuente="INE_2024")
    secciones = loader.load(str(DATA_DIR / "secciones_chiapas_muestra.csv"))
    assert all(s.fuente == "INE_2024" for s in secciones)


# --- GeoJSON Loader ---

def test_geojson_carga_muestra():
    """El GeoJSON de muestra carga 5 secciones con geometría."""
    loader = GeoJsonLoader(fuente="TEST_GEOJSON")
    secciones = loader.load(str(DATA_DIR / "secciones_tuxtla_muestra.geojson"))
    assert len(secciones) == 5


def test_geojson_tiene_geometria():
    """Todas las secciones cargadas desde GeoJSON tienen geometría."""
    loader = GeoJsonLoader()
    secciones = loader.load(str(DATA_DIR / "secciones_tuxtla_muestra.geojson"))
    assert all(s.tiene_geometria() for s in secciones)


def test_geojson_centroide_en_chiapas():
    """Los centroides deben estar dentro del bbox de Chiapas."""
    loader = GeoJsonLoader()
    secciones = loader.load(str(DATA_DIR / "secciones_tuxtla_muestra.geojson"))
    for s in secciones:
        assert 14.5 <= s.centroid_lat <= 18.0, f"Lat fuera de rango: {s.centroid_lat}"
        assert -93.5 <= s.centroid_lon <= -88.5, f"Lon fuera de rango: {s.centroid_lon}"


def test_geojson_archivo_no_existe():
    """FileNotFoundError si el GeoJSON no existe."""
    loader = GeoJsonLoader()
    with pytest.raises(FileNotFoundError):
        loader.load("/no/existe/archivo.geojson")


def test_geojson_no_feature_collection(tmp_path):
    """ValueError si el GeoJSON no es FeatureCollection."""
    p = tmp_path / "bad.geojson"
    p.write_text(json.dumps({"type": "Feature", "geometry": None, "properties": {}}))
    loader = GeoJsonLoader()
    with pytest.raises(ValueError, match="FeatureCollection"):
        loader.load(str(p))


def test_geojson_secciones_de_tuxtla():
    """Todas las secciones del GeoJSON de muestra son de Tuxtla (municipio 101)."""
    loader = GeoJsonLoader()
    secciones = loader.load(str(DATA_DIR / "secciones_tuxtla_muestra.geojson"))
    assert all(s.municipio_id == 101 for s in secciones)
