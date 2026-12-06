"""Descargador de la cartografía electoral de Chiapas (INE SIGE).

Corre con:  python3 examples/descargar_cartografia_sige.py

QUÉ HACE
--------
Intenta descargar la Base Geográfica Electoral Digital (BGED) / Marco
Geográfico Seccional de Chiapas (entidad 07) desde el SIGE del INE y
la guarda en data/cartografia_ine/. Si la descarga directa no funciona
—es lo que pasa desde esta máquina: cartografia.ine.mx no responde a
curl/requests y el SIGE descarga por formulario, sin URL directa
publicada—, el script lo dice y muestra los pasos manuales exactos.

PASOS MANUALES (cuando la descarga directa falla)
-------------------------------------------------
1. Abre https://cartografia.ine.mx/sige8/productosCartograficos/bases
   (o https://cartografia.ine.mx/ > SIGE > Bases).
2. En ENTIDAD elige "Chiapas" (07). El corte vigente es octubre 2026;
   los productos del Proceso Electoral Concurrente 2026-2027 se
   publican desde el 12 de noviembre de 2026.
3. Descarga la BGED o el Marco Geográfico Seccional (Shapefile,
   proyección UTM, un archivo por entidad).
4. Descomprime el zip en data/cartografia_ine/chiapas_07/.
5. En QGIS abre la capa de secciones y expórtala a GeoJSON:
   clic derecho a la capa > Exportar > Guardar objetos como... >
   formato GeoJSON, archivo data/cartografia_ine/secciones_chiapas.geojson
6. Verifica con el módulo del Caso N:
   python3 -c "from gis_tuxtla import cargar_secciones_geojson, \\
       verificar_conteos; s = cargar_secciones_geojson( \\
       'data/cartografia_ine/secciones_chiapas.geojson'); \\
       print(verificar_conteos(s))"
   Debe dar {1: 115, 2: 33, 13: 107} para el municipio 101
   (Tuxtla Gutiérrez, 255 secciones).

El GeoJSON debe traer en properties de cada feature: CVE_ENT ("07"),
DISTRITO_LOCAL, CVE_MUN ("101") y SECCION, y opcionalmente
LISTA_NOMINAL. Ver src/gis_tuxtla.py, función cargar_secciones_geojson.
"""
import sys
from pathlib import Path

DESTINO = Path(__file__).resolve().parents[1] / "data" / "cartografia_ine"
URL_SIGE = "https://cartografia.ine.mx/sige8/productosCartograficos/bases"

PASOS_MANUALES = """
PASOS MANUALES PARA BAJAR LA CARTOGRAFÍA DE CHIAPAS:
  1. Abre https://cartografia.ine.mx/sige8/productosCartograficos/bases
  2. En ENTIDAD elige Chiapas (07), corte octubre 2026
  3. Descarga la BGED o el Marco Geográfico Seccional (Shapefile, UTM)
  4. Descomprime en data/cartografia_ine/chiapas_07/
  5. En QGIS exporta la capa de secciones a GeoJSON:
     data/cartografia_ine/secciones_chiapas.geojson
  6. Verifica con gis_tuxtla.cargar_secciones_geojson + verificar_conteos
     (debe dar {1: 115, 2: 33, 13: 107} para el municipio 101)
"""


def intentar_descarga() -> bool:
    """Intenta la descarga directa del SIGE. Devuelve True si bajó algo.

    El SIGE no publica una URL directa por entidad: la descarga se
    genera por formulario en la página. Este intento solo comprueba si
    el sitio responde desde esta máquina; si no responde, devuelve
    False y el usuario sigue los pasos manuales.
    """
    try:
        import urllib.request
        req = urllib.request.Request(
            URL_SIGE, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=30) as resp:
            contenido = resp.read()
        print(f"SIGE responde: HTTP {resp.status} "
              f"({len(contenido)} bytes)")
        print("El SIGE descarga por formulario: no hay URL directa por "
              "entidad en la página. Sigue los pasos manuales.")
        return False
    except Exception as exc:  # noqa: BLE001 - se reporta el error tal cual
        print(f"No se pudo contactar el SIGE desde esta máquina: {exc}")
        return False


def main() -> int:
    print("=== Descarga de cartografía electoral — Chiapas (07) ===")
    print(f"Fuente: {URL_SIGE}")
    print(f"Destino: {DESTINO}")
    DESTINO.mkdir(parents=True, exist_ok=True)
    if intentar_descarga():
        print("Descarga directa completada (revisar el contenido).")
        return 0
    print("LÍMITE: la cartografía oficial NO se descargó en esta corrida.")
    print(PASOS_MANUALES)
    return 1


if __name__ == "__main__":
    sys.exit(main())
