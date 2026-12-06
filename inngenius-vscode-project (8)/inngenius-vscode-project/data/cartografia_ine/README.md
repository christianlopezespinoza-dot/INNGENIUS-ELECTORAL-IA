# Cartografía electoral del INE (SIGE) — Chiapas

Esta carpeta es el destino de la cartografía oficial de Chiapas
(entidad 07) para el Caso N (GIS base de Tuxtla Gutiérrez).

Para bajarla, corre `python3 examples/descargar_cartografia_sige.py`
y sigue los pasos manuales que muestra (el SIGE descarga por
formulario en https://cartografia.ine.mx/).

Archivos que deben quedar aquí:
- `chiapas_07/` — el Shapefile descomprimido (BGED / Marco Geográfico
  Seccional, corte octubre 2026).
- `secciones_chiapas.geojson` — la capa de secciones exportada desde
  QGIS, lista para `gis_tuxtla.cargar_secciones_geojson`.

Los archivos descargados del INE son grandes y no se versionan:
están en `.gitignore`.
