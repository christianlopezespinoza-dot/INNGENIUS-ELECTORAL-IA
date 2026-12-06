"""Tests del Caso N — GIS base de Tuxtla Gutiérrez, elecciones 2027.

Datos verificados (IEPC Chiapas, Anexo 6, Acuerdo IEPC/CG-A/066/2026,
lista nominal con corte al 31 de agosto de 2026):
  D1: 115 secciones, LN 183,763 | D2: 87 secciones, LN 181,791
  D13: 107 secciones, LN 195,575 | Municipio: 255 secciones, clave 07101
Valores verificados a mano:
  115 + 107 + 33 = 255 secciones en Tuxtla (33 del D2 es deducción)
  183,763 + 181,791 + 195,575 = 561,129 (suma de los 3 DISTRITOS,
  no la LN municipal: el D2 incluye otros 4 municipios)
  participación: 100,000 / 183,763 = 0.544179...
  % partido: 60,000 / 150,000 = 0.4
  margen: 0.45 - 0.38 = 0.07
  clave: ("07", 1, "101", 1) -> "07-01-101-0001"
"""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "inngenius_electoral" / "p03_gis" / "casos"))

from gis_tuxtla import (
    clave_seccion,
    cargar_secciones_geojson,
    distritos_tuxtla,
    indicadores_seccion,
    lista_nominal_distritos,
    margen_victoria,
    participacion,
    porcentaje_partido,
    secciones_en_tuxtla_por_distrito,
    verificar_conteos,
    verificar_secciones_municipio,
)


def test_secciones_municipio_suman_255():
    """115 (D1) + 33 (D2 en Tuxtla) + 107 (D13) = 255 secciones."""
    por_distrito = secciones_en_tuxtla_por_distrito()
    assert por_distrito == {1: 115, 2: 33, 13: 107}
    assert sum(por_distrito.values()) == 255
    assert verificar_secciones_municipio() == 255


def test_lista_nominal_distritos():
    """LN por distrito (IEPC Anexo 6) y su suma: 561,129."""
    distritos = {d["distrito_local"]: d for d in distritos_tuxtla()}
    assert distritos[1]["lista_nominal"] == 183763
    assert distritos[2]["lista_nominal"] == 181791
    assert distritos[13]["lista_nominal"] == 195575
    assert distritos[1]["secciones_distrito"] == 115
    assert distritos[2]["secciones_distrito"] == 87
    assert distritos[13]["secciones_distrito"] == 107
    assert lista_nominal_distritos() == 561129


def test_distritos_tuxtla_cabeceras_y_municipios():
    """Los 3 distritos tienen cabecera en Tuxtla; el D2 abarca 5 municipios."""
    distritos = distritos_tuxtla()
    assert len(distritos) == 3
    assert all(d["cabecera"] == "Tuxtla Gutiérrez" for d in distritos)
    d2 = next(d for d in distritos if d["distrito_local"] == 2)
    assert d2["municipios"] == [
        "Berriozábal", "Chicoasén", "Osumacinta", "San Fernando",
        "Tuxtla Gutiérrez",
    ]
    d1 = next(d for d in distritos if d["distrito_local"] == 1)
    d13 = next(d for d in distritos if d["distrito_local"] == 13)
    assert d1["municipios"] == ["Tuxtla Gutiérrez"]
    assert d13["municipios"] == ["Tuxtla Gutiérrez"]


def test_clave_seccion():
    """La clave une entidad-distrito-municipio-sección: 07-01-101-0001."""
    assert clave_seccion("07", 1, "101", 1) == "07-01-101-0001"
    assert clave_seccion("07", 13, "101", 255) == "07-13-101-0255"
    with pytest.raises(ValueError):
        clave_seccion("7", 1, "101", 1)
    with pytest.raises(ValueError):
        clave_seccion("07", 0, "101", 1)
    with pytest.raises(ValueError):
        clave_seccion("07", 1, "101", 0)


def test_participacion():
    """Participación = votos / lista nominal; 100,000/183,763 = 0.544179."""
    assert participacion(100000, 183763) == pytest.approx(0.544179, abs=1e-6)
    assert participacion(0, 183763) == 0.0
    assert participacion(183763, 183763) == 1.0
    with pytest.raises(ValueError):
        participacion(200000, 183763)
    with pytest.raises(ValueError):
        participacion(100, 0)


def test_porcentaje_partido():
    """% partido = votos del partido / votos válidos; 60,000/150,000 = 0.4."""
    assert porcentaje_partido(60000, 150000) == pytest.approx(0.4)
    assert porcentaje_partido(0, 150000) == 0.0
    with pytest.raises(ValueError):
        porcentaje_partido(160000, 150000)
    with pytest.raises(ValueError):
        porcentaje_partido(10, 0)


def test_margen_victoria():
    """Margen = % ganador − % segundo; 0.45 − 0.38 = 0.07."""
    assert margen_victoria(0.45, 0.38) == pytest.approx(0.07)
    assert margen_victoria(0.5, 0.5) == 0.0
    with pytest.raises(ValueError):
        margen_victoria(0.38, 0.45)
    with pytest.raises(ValueError):
        margen_victoria(1.2, 0.3)


def test_indicadores_seccion_juntos():
    """Los 3 indicadores en un solo llamado, con control manual."""
    ind = indicadores_seccion(
        votos_emitidos=100000, lista_nominal=183763,
        votos_ganador=67500, votos_segundo=57000, votos_validos=150000,
    )
    assert ind["participacion"] == pytest.approx(0.544179, abs=1e-6)
    assert ind["pct_ganador"] == pytest.approx(0.45)
    assert ind["pct_segundo"] == pytest.approx(0.38)
    assert ind["margen"] == pytest.approx(0.07)


def test_cargar_geojson_y_verificar_conteos(tmp_path):
    """El cargador lee un GeoJSON y el verificador exige 255 secciones."""
    ruta = tmp_path / "secciones.json"
    features = []
    # 255 secciones sintéticas con la estructura del Marco Geográfico:
    # 115 en D1, 33 en D2, 107 en D13, todas del municipio 101.
    num = 0
    for distrito, cantidad in ((1, 115), (2, 33), (13, 107)):
        for _ in range(cantidad):
            num += 1
            features.append({
                "type": "Feature",
                "properties": {
                    "CVE_ENT": "07", "DISTRITO_LOCAL": distrito,
                    "CVE_MUN": "101", "SECCION": num,
                    "LISTA_NOMINAL": 720,
                },
                "geometry": None,
            })
    ruta.write_text(json.dumps(
        {"type": "FeatureCollection", "features": features},
    ), encoding="utf-8")
    secciones = cargar_secciones_geojson(ruta)
    assert len(secciones) == 255
    assert secciones[0]["clave"] == "07-01-101-0001"
    assert verificar_conteos(secciones) == {1: 115, 2: 33, 13: 107}
    # Con 254 secciones el verificador debe rechazar.
    with pytest.raises(ValueError):
        verificar_conteos(secciones[:-1])
    # Sin el campo SECCION el cargador debe rechazar.
    ruta2 = tmp_path / "mal.json"
    ruta2.write_text(json.dumps({
        "type": "FeatureCollection",
        "features": [{"type": "Feature",
                      "properties": {"CVE_ENT": "07"}, "geometry": None}],
    }), encoding="utf-8")
    with pytest.raises(ValueError):
        cargar_secciones_geojson(ruta2)
    with pytest.raises(FileNotFoundError):
        cargar_secciones_geojson(tmp_path / "no_existe.json")
