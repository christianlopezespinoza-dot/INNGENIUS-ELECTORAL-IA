"""Caso N — GIS base de Tuxtla Gutiérrez, Chiapas, elecciones 2027.

Fuente cartográfica oficial: INE, Sistema de Información Geográfica
Electoral (SIGE), https://cartografia.ine.mx/ — Base Geográfica
Electoral Digital (BGED) / Marco Geográfico Seccional, Shapefile por
entidad, proyección UTM, corte de octubre de 2026. El Marco Geográfico
Electoral para los procesos 2026-2027 se aprobó con el Acuerdo
INE/CG526/2026. Los productos del Proceso Electoral Concurrente
2026-2027 se publican desde el 12 de noviembre de 2026.

Datos verificados (IEPC Chiapas, Anexo 6, Acuerdo IEPC/CG-A/066/2026,
lista nominal con corte al 31 de agosto de 2026):
  Distrito local  1, cabecera Tuxtla Gutiérrez: 115 secciones, LN 183,763
  Distrito local  2, cabecera Tuxtla Gutiérrez:  87 secciones, LN 181,791
    (además de Tuxtla: Berriozábal, Chicoasén, Osumacinta, San Fernando)
  Distrito local 13, cabecera Tuxtla Gutiérrez: 107 secciones, LN 195,575
    (solo el municipio de Tuxtla Gutiérrez)

Municipio de Tuxtla Gutiérrez: 255 secciones electorales, clave INEGI
07101 (entidad 07, municipio 101), distritos federales 6 y 9,
circunscripción 3. Elección local: domingo 6 de junio de 2027,
40 diputados (24 de mayoría relativa + 16 de representación
proporcional).

Límite honesto: la cartografía oficial NO se pudo descargar desde esta
máquina — cartografia.ine.mx no responde a curl/requests (error de
proxy) y la descarga del SIGE es por formulario, sin URL directa
publicada. Por eso este caso NO trae polígonos oficiales: trae la base
tabular verificada, el join por clave, las fórmulas electorales y un
mapa ESQUEMÁTICO etiquetado como tal. El script
``examples/descargar_cartografia_sige.py`` documenta los pasos exactos
para bajar el Shapefile de Chiapas y la función
``cargar_secciones_geojson`` de este módulo ya sabe leerlo una vez
convertido a GeoJSON.

Deducción aritmética (no dato del INE): los distritos 1 y 13 están
completos dentro de Tuxtla (1 municipio cada uno), así que las secciones
de Tuxtla en el distrito 2 son 255 - 115 - 107 = 33. A confirmar con el
Catálogo de Información Geoelectoral (EDMSLM) al descargar la base.
"""
from __future__ import annotations

import csv
import json
from pathlib import Path

ENTIDAD_CHIAPAS = "07"
ENTIDAD_NOMBRE = "Chiapas"
MUNICIPIO_TUXTLA = "101"
MUNICIPIO_NOMBRE = "Tuxtla Gutiérrez"
CLAVE_GEOESTADISTICA_TUXTLA = "07101"
DISTRITOS_FEDERALES_TUXTLA = (6, 9)
SECCIONES_MUNICIPIO = 255
FECHA_ELECCION = "2027-06-06"
CORTE_LISTA_NOMINAL = "2026-08-31"
CORTE_CARTOGRAFIA = "2026-10"
FUENTE_CARTOGRAFIA = "https://cartografia.ine.mx/"
FUENTE_LISTA_NOMINAL = "IEPC Chiapas, Anexo 6, Acuerdo IEPC/CG-A/066/2026"

# Distritos locales que tocan Tuxtla Gutiérrez. Secciones y lista nominal
# son totales DEL DISTRITO (IEPC Anexo 6), no del municipio: el D2
# incluye otros 4 municipios, así que su LN no es solo de Tuxtla.
DISTRITOS = (
    {
        "distrito_local": 1,
        "cabecera": "Tuxtla Gutiérrez",
        "secciones_distrito": 115,
        "secciones_en_tuxtla": 115,
        "lista_nominal": 183763,
        "municipios": ("Tuxtla Gutiérrez",),
    },
    {
        "distrito_local": 2,
        "cabecera": "Tuxtla Gutiérrez",
        "secciones_distrito": 87,
        "secciones_en_tuxtla": 33,
        "lista_nominal": 181791,
        "municipios": (
            "Berriozábal",
            "Chicoasén",
            "Osumacinta",
            "San Fernando",
            "Tuxtla Gutiérrez",
        ),
    },
    {
        "distrito_local": 13,
        "cabecera": "Tuxtla Gutiérrez",
        "secciones_distrito": 107,
        "secciones_en_tuxtla": 107,
        "lista_nominal": 195575,
        "municipios": ("Tuxtla Gutiérrez",),
    },
)


def distritos_tuxtla() -> list[dict]:
    """Los 3 distritos locales que tocan Tuxtla Gutiérrez, con datos IEPC."""
    return [dict(d, municipios=list(d["municipios"])) for d in DISTRITOS]


def secciones_en_tuxtla_por_distrito() -> dict[int, int]:
    """Secciones del municipio de Tuxtla en cada distrito local.

    D1: 115 y D13: 107 son datos directos (distritos de 1 municipio).
    D2: 33 es deducción aritmética (255 - 115 - 107), a confirmar con
    el catálogo EDMSLM del INE.
    """
    return {d["distrito_local"]: d["secciones_en_tuxtla"] for d in DISTRITOS}


def verificar_secciones_municipio() -> int:
    """Suma de secciones de Tuxtla por distrito: debe dar 255."""
    total = sum(secciones_en_tuxtla_por_distrito().values())
    if total != SECCIONES_MUNICIPIO:
        raise ValueError(
            f"las secciones por distrito suman {total}, no "
            f"{SECCIONES_MUNICIPIO}"
        )
    return total


def lista_nominal_distritos() -> int:
    """Suma de las listas nominales de los 3 distritos (561,129).

    OJO: es la suma de los DISTRITOS, no la lista nominal del municipio:
    el D2 incluye Berriozábal, Chicoasén, Osumacinta y San Fernando.
    La LN municipal solo se conoce con el catálogo por sección.
    """
    return sum(d["lista_nominal"] for d in DISTRITOS)


def clave_seccion(entidad: str, distrito_local: int, municipio: str,
                  seccion: int) -> str:
    """Clave geoelectoral de una sección: EE-DD-MMM-SSSS.

    Ej.: clave_seccion("07", 1, "101", 1) = "07-01-101-0001".
    La clave une la cartografía (polígono) con los datos (votos, LN).
    """
    if not (isinstance(entidad, str) and len(entidad) == 2
            and entidad.isdigit()):
        raise ValueError("entidad debe ser una clave de 2 dígitos, ej. '07'")
    if not 1 <= distrito_local <= 99:
        raise ValueError("distrito_local debe estar entre 1 y 99")
    if not (isinstance(municipio, str) and len(municipio) == 3
            and municipio.isdigit()):
        raise ValueError("municipio debe ser una clave de 3 dígitos, ej. '101'")
    if not 1 <= seccion <= 9999:
        raise ValueError("seccion debe estar entre 1 y 9999")
    return f"{entidad}-{distrito_local:02d}-{municipio}-{seccion:04d}"


def participacion(votos_emitidos: float, lista_nominal: float) -> float:
    """Participación = votos emitidos / lista nominal, en [0, 1]."""
    if lista_nominal <= 0:
        raise ValueError("lista_nominal debe ser > 0")
    if votos_emitidos < 0:
        raise ValueError("votos_emitidos no puede ser negativo")
    if votos_emitidos > lista_nominal:
        raise ValueError("votos_emitidos no puede superar la lista nominal")
    return float(votos_emitidos / lista_nominal)


def porcentaje_partido(votos_partido: float, votos_validos: float) -> float:
    """% de un partido = votos del partido / votos válidos, en [0, 1]."""
    if votos_validos <= 0:
        raise ValueError("votos_validos debe ser > 0")
    if votos_partido < 0:
        raise ValueError("votos_partido no puede ser negativo")
    if votos_partido > votos_validos:
        raise ValueError("votos_partido no puede superar los votos válidos")
    return float(votos_partido / votos_validos)


def margen_victoria(pct_ganador: float, pct_segundo: float) -> float:
    """Margen = % del ganador − % del segundo lugar, en puntos (0 a 1)."""
    for nombre, valor in (("pct_ganador", pct_ganador),
                          ("pct_segundo", pct_segundo)):
        if not 0.0 <= valor <= 1.0:
            raise ValueError(f"{nombre} debe estar en [0, 1]")
    if pct_segundo > pct_ganador:
        raise ValueError("pct_segundo no puede superar a pct_ganador")
    return float(pct_ganador - pct_segundo)


def indicadores_seccion(votos_emitidos: float, lista_nominal: float,
                        votos_ganador: float, votos_segundo: float,
                        votos_validos: float) -> dict:
    """Los 3 indicadores de una sección (o distrito) en un solo llamado.

    Devuelve participación, % del ganador, % del segundo y margen.
    """
    part = participacion(votos_emitidos, lista_nominal)
    pct_g = porcentaje_partido(votos_ganador, votos_validos)
    pct_s = porcentaje_partido(votos_segundo, votos_validos)
    return {
        "participacion": part,
        "pct_ganador": pct_g,
        "pct_segundo": pct_s,
        "margen": margen_victoria(pct_g, pct_s),
    }


def cargar_secciones_geojson(ruta: str | Path) -> list[dict]:
    """Lee secciones desde un GeoJSON del Marco Geográfico Seccional.

    Espera un FeatureCollection donde cada feature trae en properties:
    CVE_ENT (ej. "07"), DISTRITO_LOCAL, CVE_MUN (ej. "101"),
    SECCION y LISTA_NOMINAL (opcional). Devuelve una lista de dicts
    con la clave geoelectoral ya armada. Sirve para cuando Christian
    descargue el Shapefile del SIGE y lo convierta a GeoJSON
    (en QGIS: clic derecho a la capa > Exportar > Guardar como GeoJSON).
    """
    ruta = Path(ruta)
    if not ruta.exists():
        raise FileNotFoundError(
            f"no existe {ruta}: descarga primero la cartografía del SIGE "
            f"con examples/descargar_cartografia_sige.py"
        )
    with ruta.open(encoding="utf-8") as fh:
        datos = json.load(fh)
    if datos.get("type") != "FeatureCollection":
        raise ValueError("el GeoJSON debe ser un FeatureCollection")
    secciones = []
    for i, feat in enumerate(datos.get("features", [])):
        props = feat.get("properties") or {}
        for campo in ("CVE_ENT", "DISTRITO_LOCAL", "CVE_MUN", "SECCION"):
            if campo not in props:
                raise ValueError(
                    f"feature {i}: falta el campo {campo} en properties"
                )
        secciones.append({
            "clave": clave_seccion(
                str(props["CVE_ENT"]),
                int(props["DISTRITO_LOCAL"]),
                str(props["CVE_MUN"]),
                int(props["SECCION"]),
            ),
            "entidad": str(props["CVE_ENT"]),
            "distrito_local": int(props["DISTRITO_LOCAL"]),
            "municipio": str(props["CVE_MUN"]),
            "seccion": int(props["SECCION"]),
            "lista_nominal": props.get("LISTA_NOMINAL"),
            "geometria": feat.get("geometry"),
        })
    return secciones


def verificar_conteos(secciones: list[dict]) -> dict:
    """Verifica una lista de secciones cargadas contra los datos oficiales.

    Comprueba: 255 secciones del municipio 101 y que los distritos
    locales presentes sean 1, 2 y 13. Devuelve el conteo por distrito.
    """
    por_distrito: dict[int, int] = {}
    for sec in secciones:
        if sec["municipio"] != MUNICIPIO_TUXTLA:
            raise ValueError(
                f"sección {sec['clave']}: municipio {sec['municipio']}, "
                f"se esperaba {MUNICIPIO_TUXTLA} (Tuxtla Gutiérrez)"
            )
        por_distrito[sec["distrito_local"]] = (
            por_distrito.get(sec["distrito_local"], 0) + 1
        )
    total = sum(por_distrito.values())
    if total != SECCIONES_MUNICIPIO:
        raise ValueError(
            f"se cargaron {total} secciones, se esperaban "
            f"{SECCIONES_MUNICIPIO} en Tuxtla Gutiérrez"
        )
    if set(por_distrito) != {1, 2, 13}:
        raise ValueError(
            f"distritos presentes {sorted(por_distrito)}, "
            "se esperaban 1, 2 y 13"
        )
    return por_distrito


def escribir_tabla_distritos(ruta: str | Path) -> Path:
    """Escribe la tabla base de distritos en CSV (datos IEPC verificados)."""
    ruta = Path(ruta)
    ruta.parent.mkdir(parents=True, exist_ok=True)
    with ruta.open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow([
            "distrito_local", "cabecera", "secciones_distrito",
            "secciones_en_tuxtla", "lista_nominal_distrito",
            "municipios_distrito",
        ])
        for d in DISTRITOS:
            w.writerow([
                d["distrito_local"],
                d["cabecera"],
                d["secciones_distrito"],
                d["secciones_en_tuxtla"],
                d["lista_nominal"],
                "; ".join(d["municipios"]),
            ])
    return ruta


def resumen_gis() -> dict:
    """Números clave del GIS base, ya calculados."""
    return {
        "entidad": ENTIDAD_CHIAPAS,
        "municipio": MUNICIPIO_TUXTLA,
        "clave_geoestadistica": CLAVE_GEOESTADISTICA_TUXTLA,
        "secciones_municipio": verificar_secciones_municipio(),
        "distritos_locales": [1, 2, 13],
        "distritos_federales": list(DISTRITOS_FEDERALES_TUXTLA),
        "lista_nominal_distritos": lista_nominal_distritos(),
        "fecha_eleccion": FECHA_ELECCION,
        "diputados": {"mayoria_relativa": 24, "representacion_proporcional": 16},
        "poligonos_oficiales": False,
        "fuente_cartografia": FUENTE_CARTOGRAFIA,
    }
