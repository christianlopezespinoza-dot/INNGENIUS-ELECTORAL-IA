"""Ejemplo — Fórmula PyPyRiPaU.

Corre con:  python examples/pypiripau.py
Genera en examples/salidas/:
  - triangulo_pypiripau.svg

Puntos de ejemplo (x, y, IPS):
  P1 = (0, 0, 10), P2 = (4, 0, 20), P3 = (0, 3, 30)
Casos:
  1) Q dentro: (1, 1) -> IPS 19.17
  2) Q fuera, en la cola: (5, 0) -> IPS lineal 22.5, con cola 22.28
  3) Q en el centroide: IPS = media = 20
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from pypiripau import ips_rango_3_puntos, pichar_ips

SALIDAS = Path(__file__).resolve().parent / "salidas"
SALIDAS.mkdir(exist_ok=True)

PUNTOS = [(0, 0, 10), (4, 0, 20), (0, 3, 30)]
QUERIES = [(1, 1), (5, 0), (4 / 3, 1)]


def dibujar_svg(ruta: Path, puntos, queries):
    """Triángulo, vértices con su IPS y los puntos Q consultados."""
    # Escala simple: 1 unidad = 90 px, origen en (60, 300)
    def px(x):
        return 60 + x * 90

    def py(y):
        return 300 - y * 90

    partes = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="600" height="360" viewBox="0 0 600 360" font-family="Arial, sans-serif">',
        '<rect width="100%" height="100%" fill="white"/>',
        '<text x="300" y="28" text-anchor="middle" font-size="17" font-weight="bold">PyPyRiPaU — triangulación de IPS</text>',
    ]
    xs = [px(p[0]) for p in puntos]
    ys = [py(p[1]) for p in puntos]
    partes.append(f'<polygon points="{xs[0]},{ys[0]} {xs[1]},{ys[1]} {xs[2]},{ys[2]}" fill="#dbeafe" stroke="#2563eb" stroke-width="2"/>')
    for (x, y, v) in puntos:
        partes.append(f'<circle cx="{px(x)}" cy="{py(y)}" r="7" fill="#2563eb"/>')
        partes.append(f'<text x="{px(x)+12}" y="{py(y)-8}" font-size="13">IPS {v}</text>')
    for (x, y) in queries:
        r = pichar_ips(puntos, (x, y))
        color = "#059669" if r["dentro_del_triangulo"] else "#db2777"
        partes.append(f'<circle cx="{px(x)}" cy="{py(y)}" r="6" fill="{color}"/>')
        partes.append(
            f'<text x="{px(x)+10}" y="{py(y)+18}" font-size="12" fill="{color}">Q({x:.2f},{y:.2f}) IPS {r["ips"]:.2f}</text>'
        )
    partes.append('<text x="60" y="340" font-size="12" fill="#374151">Verde = dentro del triángulo. Rosa = fuera, en la cola (sin recortar).</text>')
    partes.append("</svg>")
    ruta.write_text("\n".join(partes), encoding="utf-8")
    return ruta


if __name__ == "__main__":
    rango = ips_rango_3_puntos(PUNTOS)
    print("Rango de 3 puntos:")
    print(f"  IPS min {rango['ips_min']} | max {rango['ips_max']} | media {rango['ips_media']} | rango {rango['rango']}")
    print(f"  Área del triángulo {rango['area_triangulo']:.2f} | centroide {rango['centroide']}")
    for q in QUERIES:
        r = pichar_ips(PUNTOS, q)
        donde = "dentro" if r["dentro_del_triangulo"] else "FUERA, en la cola"
        print(f"\nQ={q} ({donde}):")
        print(f"  λ = {[round(l, 4) for l in r['lambdas']]}")
        print(f"  IPS lineal = {r['ips_lineal']:.4f} | factor cola = {r['factor_cola']:.4f} | IPS = {r['ips']:.4f}")
    dibujar_svg(SALIDAS / "triangulo_pypiripau.svg", PUNTOS, QUERIES)
    print(f"\n-> triangulo_pypiripau.svg en {SALIDAS}")
