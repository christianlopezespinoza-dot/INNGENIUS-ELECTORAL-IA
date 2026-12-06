"""Descargador de cartografía electoral de Chiapas — INE SIGE8.

Corre con:  python3 examples/descargar_cartografia_sige.py

QUÉ HACE
--------
1. Verifica si cartografia.ine.mx/sige8/ responde desde esta máquina.
2. Si responde: muestra las rutas exactas de navegación para cada
   descarga (el SIGE descarga por formulario, sin URL directa).
3. Si no responde: muestra los mismos pasos y el diagnóstico de red.
4. En ambos casos documenta el flujo completo:
   SIGE8 → Shapefile → QGIS → GeoJSON → gis_tuxtla → verificar_conteos

Fuente oficial:  https://cartografia.ine.mx/sige8/
Guía del sistema: guia_sige8.pdf (agosto 2025, INE DERFE)
"""
from __future__ import annotations

import sys
import urllib.request
from pathlib import Path

# ---------------------------------------------------------------------------
# Constantes
# ---------------------------------------------------------------------------
URL_SIGE8       = "https://cartografia.ine.mx/sige8/"
URL_BASES       = "https://cartografia.ine.mx/sige8/productosCartograficos/bases"
URL_CATALOGOS   = "https://cartografia.ine.mx/sige8/productosCartograficos/catalogos"
URL_PLANOS      = "https://cartografia.ine.mx/sige8/productosCartograficos/planosMapa"

DESTINO_BASE    = Path(__file__).resolve().parents[1] / "data" / "cartografia_ine"
DESTINO_CHIAPAS = DESTINO_BASE / "chiapas_07"
GEOJSON_DESTINO = DESTINO_BASE / "secciones_chiapas.geojson"
GEOJSON_TUXTLA  = DESTINO_BASE / "secciones_tuxtla_101.geojson"

# ---------------------------------------------------------------------------
# Pasos manuales con rutas exactas del SIGE8 (guia_sige8.pdf, agosto 2025)
# ---------------------------------------------------------------------------

PASO_1_SHAPEFILE = """
╔══════════════════════════════════════════════════════════════════════╗
║  DESCARGA 1 — Shapefile de secciones electorales de Chiapas         ║
║  Producto: MGS – Marco Geográfico Seccional (Por Entidad)           ║
╚══════════════════════════════════════════════════════════════════════╝

Ruta en SIGE8:
  Productos Cartográficos → Bases → MGS (Por Entidad Federativa)
  {url}

Pasos:
  1. Selecciona  Entidad   →  07 Chiapas
  2. Selecciona  Formato   →  Shapefile
  3. Clic en    [Descargar]
  4. Descomprime el ZIP en:
       {destino}

El ZIP contiene polígonos de TODAS las secciones de Chiapas.
Proyección: UTM. Cada feature tiene properties:
  CVE_ENT, SECCION, CVE_MUN, DISTRITO_LOCAL, DISTRITO_FED, etc.
""".format(url=URL_BASES, destino=DESTINO_CHIAPAS)

PASO_2_EDMSLM = """
╔══════════════════════════════════════════════════════════════════════╗
║  DESCARGA 2 — Catálogo EDMSLM (confirma 33 secciones D2 en Tuxtla) ║
║  Producto: Catálogo de Información Geoelectoral (EDMSLM)            ║
╚══════════════════════════════════════════════════════════════════════╝

Ruta en SIGE8:
  Productos Cartográficos → Catálogos → EDMSLM
  {url}

Pasos:
  1. Selecciona  Cobertura →  Estatal → 07 Chiapas
  2. Selecciona  Formato   →  XLS  (o TXT)
  3. Clic en    [Descargar]

Columnas clave: ENTIDAD | DISTRITO_LOCAL | MUNICIPIO | SECCION
Filtra por MUNICIPIO = 101 y ENTIDAD = 7 para ver las 255 secciones
de Tuxtla Gutiérrez con su distrito local asignado.
Debe confirmar: D1=115, D2=33 (deducción), D13=107.
""".format(url=URL_CATALOGOS)

PASO_3_CSDEL = """
╔══════════════════════════════════════════════════════════════════════╗
║  DESCARGA 3 — Catálogo CSDEL (secciones con distritos locales)      ║
║  Producto: Catálogo de Secciones con Distritos Locales (CSDEL)      ║
╚══════════════════════════════════════════════════════════════════════╝

Ruta en SIGE8:
  Productos Cartográficos → Catálogos → CSDEL
  {url}

Pasos:
  1. Selecciona  Cobertura →  Estatal → 07 Chiapas
  2. Selecciona  Formato   →  XLS
  3. Clic en    [Descargar]

Permite cruzar clave_seccion → distrito_local para todo Chiapas.
""".format(url=URL_CATALOGOS)

PASO_4_CEM = """
╔══════════════════════════════════════════════════════════════════════╗
║  DESCARGA 4 — Carta Electoral Municipal (CEM) Tuxtla Gutiérrez      ║
║  Producto: Carta Electoral Municipal (CEM) — PDF                    ║
╚══════════════════════════════════════════════════════════════════════╝

Ruta en SIGE8:
  Productos Cartográficos → Planos - Mapas → Carta Electoral Municipal
  {url}

Pasos:
  1. Selecciona  Distritación →  Local
  2. Selecciona  Corte        →  el más reciente disponible
  3. Selecciona  Entidad      →  07 Chiapas
  4. Selecciona  Municipio    →  101 Tuxtla Gutiérrez
  5. Clic en    [Descargar]

Muestra todas las secciones del municipio con límites distritales.
Útil para verificación visual antes de cargar al sistema.
""".format(url=URL_PLANOS)

PASO_5_QGIS = """
╔══════════════════════════════════════════════════════════════════════╗
║  CONVERSIÓN — Shapefile → GeoJSON con QGIS                          ║
╚══════════════════════════════════════════════════════════════════════╝

Una vez descargado el Shapefile del MGS (Paso 1):

Opción A — QGIS (interfaz gráfica):
  1. Abre QGIS
  2. Arrastra el archivo .shp al panel de capas
  3. Clic derecho en la capa → Exportar → Guardar objetos como...
  4. Formato: GeoJSON
  5. Ruta: {geojson}
  6. SCR: EPSG:4326 (WGS84) — reprojectar si el original es UTM
  7. Opcional: aplica filtro  "CVE_MUN" = '101'  para solo Tuxtla
     y guarda como: {geojson_tuxtla}

Opción B — ogr2ogr (línea de comandos, si está instalado):
  # Todo Chiapas:
  ogr2ogr -f GeoJSON -t_srs EPSG:4326 \\
    {geojson} \\
    {shp}

  # Solo Tuxtla Gutiérrez (municipio 101):
  ogr2ogr -f GeoJSON -t_srs EPSG:4326 \\
    -where "CVE_MUN = '101'" \\
    {geojson_tuxtla} \\
    {shp}

  # Instalar ogr2ogr (si no está):
  sudo apt install gdal-bin

""".format(
    geojson=GEOJSON_DESTINO,
    geojson_tuxtla=GEOJSON_TUXTLA,
    shp=DESTINO_CHIAPAS / "secciones.shp",
)

PASO_6_VERIFICACION = """
╔══════════════════════════════════════════════════════════════════════╗
║  VERIFICACIÓN — cargar_secciones_geojson + verificar_conteos        ║
╚══════════════════════════════════════════════════════════════════════╝

Desde la raíz del repo:

  python3 -c "
  import sys; sys.path.insert(0, 'inngenius_electoral/p03_gis/casos')
  from gis_tuxtla import cargar_secciones_geojson, verificar_conteos
  secs = cargar_secciones_geojson('{geojson_tuxtla}')
  print('Secciones cargadas:', len(secs))
  conteo = verificar_conteos(secs)
  print('Por distrito:', conteo)
  # Esperado: {{1: 115, 2: 33, 13: 107}} — 255 total
  "

Si verificar_conteos lanza ValueError, revisar:
  - Que CVE_MUN = '101' en todos los features (solo Tuxtla)
  - Que los distritos locales presentes sean 1, 2 y 13
  - Que el total sea exactamente 255 secciones
""".format(geojson_tuxtla=GEOJSON_TUXTLA)

RESUMEN_DESCARGAS = """
╔══════════════════════════════════════════════════════════════════════╗
║  RESUMEN — Descargas del SIGE8 para el Caso N (Tuxtla 2027)         ║
╠══════════════════════════════════════════════════════════════════════╣
║  #  Producto          Sección SIGE8              Para qué            ║
║  1  MGS (Shapefile)   Bases → MGS Por Entidad    Polígonos oficiales ║
║  2  EDMSLM (XLS)      Catálogos → EDMSLM         Confirmar 33 del D2 ║
║  3  CSDEL (XLS)       Catálogos → CSDEL          Cruce seccion→dist  ║
║  4  CEM (PDF)         Planos → CEM               Verificación visual  ║
╚══════════════════════════════════════════════════════════════════════╝
URL base: https://cartografia.ine.mx/sige8/
Guía:     guia_sige8.pdf (INE DERFE, agosto 2025)
Acuerdo:  INE/CG526/2026 — Marco Geográfico Electoral 2026-2027
"""


# ---------------------------------------------------------------------------
# Verificación de conectividad
# ---------------------------------------------------------------------------

def verificar_conectividad() -> tuple[bool, str]:
    """Comprueba si el SIGE8 responde desde esta máquina.

    Returns
    -------
    (responde, mensaje):
        responde — True si HTTP 200, False en cualquier otro caso.
        mensaje  — descripción del resultado.
    """
    try:
        req = urllib.request.Request(
            URL_SIGE8, headers={"User-Agent": "Mozilla/5.0 INNGENIUS-Electoral"}
        )
        with urllib.request.urlopen(req, timeout=15) as resp:
            return True, f"HTTP {resp.status} — {len(resp.read())} bytes"
    except Exception as exc:  # noqa: BLE001
        return False, str(exc)


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main() -> int:
    print("=" * 70)
    print("  INNGENIUS Electoral IA — Cartografía SIGE8")
    print("  Caso N: Tuxtla Gutiérrez, Chiapas — Elecciones 2027")
    print("=" * 70)

    # Crear directorios de destino
    DESTINO_CHIAPAS.mkdir(parents=True, exist_ok=True)

    # Verificar conectividad
    print(f"\nVerificando conectividad con {URL_SIGE8} ...")
    responde, mensaje = verificar_conectividad()
    if responde:
        print(f"  ✅ SIGE8 responde: {mensaje}")
        print("  El sistema descarga por formulario; no hay URL directa.")
        print("  Navega manualmente con los pasos que se muestran abajo.\n")
    else:
        print(f"  ❌ SIGE8 no responde desde esta máquina: {mensaje}")
        print("  Usa los pasos manuales desde otro equipo o red.\n")

    # Mostrar todos los pasos
    print(RESUMEN_DESCARGAS)
    print(PASO_1_SHAPEFILE)
    print(PASO_2_EDMSLM)
    print(PASO_3_CSDEL)
    print(PASO_4_CEM)
    print(PASO_5_QGIS)
    print(PASO_6_VERIFICACION)

    print("=" * 70)
    print("  Ruta de destino:", DESTINO_BASE)
    print("  Una vez descargado el GeoJSON, corre el Paso 6 para verificar.")
    print("=" * 70)

    return 0 if responde else 1


if __name__ == "__main__":
    sys.exit(main())
