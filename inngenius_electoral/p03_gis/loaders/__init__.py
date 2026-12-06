"""Cargadores de datos geoespaciales electorales."""
from .csv_loader import CsvSeccionLoader
from .geojson_loader import GeoJsonLoader

__all__ = ["CsvSeccionLoader", "GeoJsonLoader"]
