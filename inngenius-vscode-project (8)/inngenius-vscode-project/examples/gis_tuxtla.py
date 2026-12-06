"""Caso N — GIS base de Tuxtla Gutiérrez, elecciones 2027.

Corre con:  python3 examples/gis_tuxtla.py
Genera en examples/salidas/:
  - tabla_gis_tuxtla.csv (base de distritos + escenario SINTÉTICO)
  - grafica_gis_tuxtla.svg (mapa ESQUEMÁTICO de los 3 distritos)

Fuente: INE SIGE (https://cartografia.ine.mx/), IEPC Chiapas Anexo 6.
Elección: domingo 6 de junio de 2027, 40 diputados (24 MR + 16 RP).

Sigue los 5 pasos de la plantilla microMathematics:
intervalo -> función -> tabla -> análisis -> gráfica.

LÍMITE HONESTO: los polígonos oficiales del INE NO se pudieron
descargar desde esta máquina (cartografia.ine.mx no responde a
curl/requests y la descarga es por formulario). El mapa de este ejemplo
es ESQUEMÁTICO: 3 bloques con anchos proporcionales a las secciones de
Tuxtla en cada distrito (115 / 33 / 107), NO es cartografía oficial.
Los votos del ejemplo son SINTÉTICOS, solo para demostrar las fórmulas;
los resultados reales llegan con el PREP del IEPC en 2027.
Para bajar la cartografía real, ver examples/descargar_cartografia_sige.py.
"""
import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from gis_tuxtla import (
    DISTRITOS,
    SECCIONES_MUNICIPIO,
    distritos_tuxtla,
    indicadores_seccion,
    lista_nominal_distritos,
    resumen_gis,
    verificar_secciones_municipio,
)

SALIDAS = Path(__file__).resolve().parent / "salidas"
SALIDAS.mkdir(exist_ok=True)

# Escenario SINTÉTICO por distrito (votos inventados, solo para probar
# las fórmulas). D2 se toma como distrito completo (87 secciones).
ESCENARIO_SINTETICO = {
    1: {"votos_emitidos": 100000, "votos_validos": 96000,
        "votos_ganador": 43200, "votos_segundo": 36480},
    2: {"votos_emitidos": 95000, "votos_validos": 91000,
        "votos_ganador": 40040, "votos_segundo": 35490},
    13: {"votos_emitidos": 110000, "votos_validos": 105000,
         "votos_ganador": 48300, "votos_segundo": 38850},
}

# Anchos del esquema proporcionales a las secciones de Tuxtla por distrito.
COLORES = {1: "#7c3aed", 2: "#f59e0b", 13: "#059669"}


def mapa_esquematico_svg(ruta: Path) -> Path:
    """Mapa ESQUEMÁTICO: 3 bloques, anchos según secciones en Tuxtla."""
    ancho_total, alto = 600, 300
    x = 20
    bloques = []
    for d in DISTRITOS:
        dist = d["distrito_local"]
        ancho = int(round(d["secciones_en_tuxtla"] / SECCIONES_MUNICIPIO
                          * (ancho_total - 40)))
        color = COLORES[dist]
        cx = x + ancho // 2
        bloques.append(
            f'<rect x="{x}" y="60" width="{ancho}" height="170" '
            f'fill="{color}" fill-opacity="0.85" stroke="#111827" '
            f'stroke-width="2"/>'
            f'<text x="{cx}" y="130" text-anchor="middle" font-size="22" '
            f'font-weight="bold" fill="white">D{dist}</text>'
            f'<text x="{cx}" y="158" text-anchor="middle" font-size="13" '
            f'fill="white">{d["secciones_en_tuxtla"]} secciones</text>'
            f'<text x="{cx}" y="180" text-anchor="middle" font-size="13" '
            f'fill="white">LN {d["lista_nominal"]:,}</text>'
            f'<text x="{cx}" y="205" text-anchor="middle" font-size="12" '
            f'fill="white">en Tuxtla</text>'
        )
        x += ancho
    svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" width="600" height="300" '
        'font-family="sans-serif">'
        '<rect width="600" height="300" fill="#f9fafb"/>'
        '<text x="300" y="28" text-anchor="middle" font-size="18" '
        'font-weight="bold" fill="#111827">Tuxtla Gutiérrez — Distritos '
        'locales 1, 2 y 13 (Elecciones 2027)</text>'
        '<text x="300" y="50" text-anchor="middle" font-size="13" '
        'fill="#b91c1c" font-weight="bold">ESQUEMA — NO ES CARTOGRAFÍA '
        'OFICIAL DEL INE</text>'
        + "".join(bloques) +
        '<text x="300" y="260" text-anchor="middle" font-size="12" '
        'fill="#374151">255 secciones en el municipio (clave INEGI 07101) '
        '· D1: 115 · D2: 33 en Tuxtla (de 87) · D13: 107</text>'
        '<text x="300" y="282" text-anchor="middle" font-size="12" '
        'fill="#374151">Anchos proporcionales a secciones en Tuxtla · '
        'Polígonos reales: INE SIGE, https://cartografia.ine.mx/</text>'
        '</svg>'
    )
    ruta.write_text(svg, encoding="utf-8")
    return ruta


def caso_gis_tuxtla():
    r = resumen_gis()
    print("=== N) GIS base de Tuxtla Gutiérrez — Elecciones 2027 ===")
    print(f"Elección: {r['fecha_eleccion']} · {r['diputados']['mayoria_relativa']} MR "
          f"+ {r['diputados']['representacion_proporcional']} RP = 40 diputados")
    print(f"Municipio: Tuxtla Gutiérrez, clave INEGI "
          f"{r['clave_geoestadistica']}, entidad {r['entidad']} Chiapas")
    print(f"Secciones en el municipio: {r['secciones_municipio']} "
          f"(D1: 115 + D2: 33 + D13: 107)")
    print(f"Distritos locales: {r['distritos_locales']} · federales: "
          f"{r['distritos_federales']} · circunscripción 3")
    print(f"Suma de LN de los 3 distritos: {r['lista_nominal_distritos']:,} "
          "(NO es la LN municipal: el D2 incluye 4 municipios más)")
    print("Deducción: D2 aporta 33 secciones a Tuxtla (255 - 115 - 107), "
          "a confirmar con el catálogo EDMSLM del INE.")
    print("Polígonos oficiales del INE: NO descargados (el SIGE no responde "
          "desde esta máquina y la descarga es por formulario).")
    print("Mapa de este caso: ESQUEMÁTICO. Votos del ejemplo: SINTÉTICOS.")

    filas = []
    for d in distritos_tuxtla():
        dist = d["distrito_local"]
        esc = ESCENARIO_SINTETICO[dist]
        ind = indicadores_seccion(
            esc["votos_emitidos"], d["lista_nominal"],
            esc["votos_ganador"], esc["votos_segundo"],
            esc["votos_validos"],
        )
        print(f"D{dist}: LN {d['lista_nominal']:,} · secciones en Tuxtla "
              f"{d['secciones_en_tuxtla']} · participación SINTÉTICA "
              f"{ind['participacion']:.4f} · ganador {ind['pct_ganador']:.2%} "
              f"· margen {ind['margen']:.2%}")
        filas.append([
            dist, d["cabecera"], d["secciones_distrito"],
            d["secciones_en_tuxtla"], d["lista_nominal"],
            esc["votos_emitidos"], f"{ind['participacion']:.4f}",
            f"{ind['pct_ganador']:.4f}", f"{ind['pct_segundo']:.4f}",
            f"{ind['margen']:.4f}",
        ])
    with (SALIDAS / "tabla_gis_tuxtla.csv").open(
            "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow([
            "distrito_local", "cabecera", "secciones_distrito",
            "secciones_en_tuxtla", "lista_nominal_distrito",
            "votos_emitidos_SINTETICO", "participacion_SINTETICO",
            "pct_ganador_SINTETICO", "pct_segundo_SINTETICO",
            "margen_SINTETICO",
        ])
        w.writerows(filas)
    mapa_esquematico_svg(SALIDAS / "grafica_gis_tuxtla.svg")
    print("-> tabla_gis_tuxtla.csv y grafica_gis_tuxtla.svg")
    print("Verificación: secciones por distrito suman "
          f"{verificar_secciones_municipio()} = 255.")


if __name__ == "__main__":
    caso_gis_tuxtla()
