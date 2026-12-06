# Caso N — GIS base de Tuxtla Gutiérrez, elecciones 2027

## Qué es

El GIS base (Sistema de Información Geográfica) de Tuxtla Gutiérrez
para las elecciones locales de Chiapas del **domingo 6 de junio de
2027**, en las que se renuevan **40 diputados** (24 de mayoría
relativa + 16 de representación proporcional) y los ayuntamientos.

La fórmula del GIS, en una línea:

```
GIS_electoral = Capas_INE + Join_por_clave + Indicadores
```

## La fórmula, paso a paso (plantilla microMathematics)

1. **Intervalo / territorio.** Municipio de Tuxtla Gutiérrez, Chiapas:
   clave INEGI **07101** (entidad 07, municipio 101), **255 secciones
   electorales**, distritos locales **1, 2 y 13** (cabecera Tuxtla),
   distritos federales **6 y 9**, circunscripción 3.
2. **Función / capas.** La cartografía oficial es la del INE (SIGE):
   entidad → distrito federal → distrito local → municipio → sección.
3. **Tabla.** La base tabular verificada está en
   `examples/salidas/tabla_gis_tuxtla.csv` y la genera
   `examples/gis_tuxtla.py` desde `src/gis_tuxtla.py`.
4. **Análisis.** Tres indicadores por sección o distrito:
   ```
   Participación = votos_emitidos / lista_nominal
   %_partido    = votos_partido / votos_válidos
   Margen       = %_ganador − %_segundo_lugar
   ```
5. **Proyección / mapa.** `examples/salidas/grafica_gis_tuxtla.svg`:
   mapa **esquemático** de los 3 distritos (ver el límite abajo).

## Datos verificados

Lista nominal con corte al **31 de agosto de 2026** (IEPC Chiapas,
Anexo 6, Acuerdo IEPC/CG-A/066/2026):

| Distrito local | Cabecera | Secciones (distrito) | Secciones en Tuxtla | Lista nominal |
|---|---|---|---|---|
| 1 | Tuxtla Gutiérrez | 115 | 115 | 183,763 |
| 2 | Tuxtla Gutiérrez | 87 | 33* | 181,791 |
| 13 | Tuxtla Gutiérrez | 107 | 107 | 195,575 |
| **Total** | | **309** | **255** | **561,129**† |

\* Las 33 secciones de Tuxtla en el D2 son **deducción aritmética**
(255 − 115 − 107), porque los distritos 1 y 13 están completos dentro
de Tuxtla (1 municipio cada uno). A confirmar con el Catálogo de
Información Geoelectoral (EDMSLM) del INE al descargar la base.

† La suma 561,129 es la de los **3 distritos**, no la lista nominal
del municipio: el D2 incluye además Berriozábal, Chicoasén,
Osumacinta y San Fernando. La LN municipal solo se conoce con el
catálogo por sección.

## Fuentes

- Cartografía: INE, Sistema de Información Geográfica Electoral
  (SIGE), https://cartografia.ine.mx/ — Base Geográfica Electoral
  Digital (BGED) / Marco Geográfico Seccional, Shapefile por entidad,
  proyección UTM, corte de octubre de 2026. Marco Geográfico Electoral
  2026-2027 aprobado por Acuerdo INE/CG526/2026. Productos del Proceso
  Electoral Concurrente 2026-2027 desde el 12 de noviembre de 2026.
- Lista nominal y distritos: IEPC Chiapas, Anexo 6 (Proceso Electoral
  Local Ordinario 2027), Acuerdo IEPC/CG-A/066/2026.
- Clave del municipio: INEGI, Marco Geoestadístico, Tuxtla Gutiérrez
  **07101**; población Censo 2020: 604,147 habitantes.

## Límites, dichos de frente

1. **Los polígonos oficiales NO están en este caso.** Desde esta
   máquina, `cartografia.ine.mx` no responde a curl ni a requests
   (error de proxy) y la descarga del SIGE es por formulario, sin URL
   directa publicada. No se inventó ninguna geometría: el mapa es un
   **esquema** con bloques de ancho proporcional a las secciones
   (115 / 33 / 107) y lo dice en el propio SVG.
2. **Los votos del ejemplo son SINTÉTICOS.** Solo demuestran las
   fórmulas. Los resultados reales llegan con el PREP del IEPC
   Chiapas en 2027; entonces se hace el join por clave de sección y
   se colorea el mapa real.
3. **La deducción de 33 secciones del D2 en Tuxtla** debe confirmarse
   con el catálogo EDMSLM cuando se descargue la base.
4. Para bajar la cartografía real, seguir
   `examples/descargar_cartografia_sige.py`. Una vez convertida a
   GeoJSON (QGIS: Exportar > GeoJSON), `gis_tuxtla.py` ya sabe leerla
   (`cargar_secciones_geojson`) y verificarla (`verificar_conteos`:
   debe dar {1: 115, 2: 33, 13: 107}).

## Archivos

- `src/gis_tuxtla.py` — distritos, fórmulas, join por clave
  (`EE-DD-MMM-SSSS`, ej. `07-01-101-0001`), cargador GeoJSON.
- `examples/gis_tuxtla.py` — ejemplo: tabla + mapa esquemático.
- `examples/descargar_cartografia_sige.py` — intento de descarga +
  pasos manuales exactos para el SIGE.
- `tests/test_gis_tuxtla.py` — 9 tests nuevos (**156 tests en total**).
- `docs/GIS_TUXTLA.md` — este documento.

## Cómo correrlo (HP con Kali)

```bash
python3 examples/gis_tuxtla.py
python3 -m pytest tests -v
python3 examples/descargar_cartografia_sige.py
```
