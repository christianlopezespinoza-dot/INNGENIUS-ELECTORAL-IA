"""Fórmula PyPyRiPaU — pichar IPS en un rango de 3 puntos, sin perder la cola.

Interpretación que se arma aquí, dicha en claro para que Christian la
corrija si IPS era otra cosa:
  * IPS = Índice de Picheo Sintético: un valor v asociado a un punto (x, y).
  * Los 3 puntos son los vértices de un triángulo:
        P1 = (x1, y1, v1), P2 = (x2, y2, v2), P3 = (x3, y3, v3)
  * "Pichar IPS" = invitar a los 3 puntos a aportar su valor a un
    punto nuevo Q. En el lenguaje coloquial de Christian, pichar
    significa invitar, y aquí cada vértice "picha" su IPS con su
    peso baricéntrico.
  * "Triangular el picheo" = interpolar con coordenadas baricéntricas
    λ1, λ2, λ3, con λ1+λ2+λ3 = 1.
  * "Sin perder la cola" = si Q está FUERA del triángulo, NO se
    recorta al borde (eso perdería la cola). Se extrapola con la
    misma fórmula baricéntrica y se amortigua la desviación con un
    factor fraccionario, para que la cola siga existiendo pero no
    se dispare.

Fórmula, estilo Fuenlabrada, paso a paso:
  1. Área del triángulo:
        A = 0.5 · |det(P2-P1, P3-P1)|
     Si A = 0, los 3 puntos son colineales y no hay triángulo.
  2. Coordenadas baricéntricas de Q:
        Q = λ1·P1 + λ2·P2 + λ3·P3,   λ1+λ2+λ3 = 1
     Dentro del triángulo si λi >= 0 para los tres.
  3. IPS lineal (triangulación):
        IPS_lineal(Q) = λ1·v1 + λ2·v2 + λ3·v3
  4. Cola: distancia d de Q al triángulo (0 si está dentro),
     escala L = lado más largo, d_norm = d / L,
        factor_cola = 1 / (1 + d_norm)^α,   α = 0.5 estándar
     IPS con cola:
        IPS(Q) = v_centroide + (IPS_lineal(Q) - v_centroide) · factor_cola
     Dentro: factor_cola = 1, IPS = IPS_lineal.
     Fuera: factor_cola < 1, la desviación se amortigua con raíz
     cuadrada, no se recorta a cero ni se deja crecer lineal sin fin.
     La cola se conserva: la dirección se mantiene, la magnitud se frena.

Si IPS era otra cosa (por ejemplo, un índice de béisbol por
lanzamiento, o un índice de trading), cambia solo qué es v:
la triangulación y la cola no cambian.
"""
from __future__ import annotations

import math

ALPHA_COLA = 0.5


def area_triangulo(p1, p2, p3) -> float:
    """A = 0.5 * |det(P2-P1, P3-P1)|."""
    x1, y1 = float(p1[0]), float(p1[1])
    x2, y2 = float(p2[0]), float(p2[1])
    x3, y3 = float(p3[0]), float(p3[1])
    return 0.5 * abs((x2 - x1) * (y3 - y1) - (x3 - x1) * (y2 - y1))


def centroide(p1, p2, p3) -> tuple[float, float]:
    return (
        (float(p1[0]) + float(p2[0]) + float(p3[0])) / 3,
        (float(p1[1]) + float(p2[1]) + float(p3[1])) / 3,
    )


def _distancia_punto_segmento(q, a, b) -> float:
    """Distancia de Q al segmento AB."""
    qx, qy = float(q[0]), float(q[1])
    ax, ay = float(a[0]), float(a[1])
    bx, by = float(b[0]), float(b[1])
    dx, dy = bx - ax, by - ay
    largo2 = dx * dx + dy * dy
    if largo2 == 0:
        return math.hypot(qx - ax, qy - ay)
    t = max(0.0, min(1.0, ((qx - ax) * dx + (qy - ay) * dy) / largo2))
    px, py = ax + t * dx, ay + t * dy
    return math.hypot(qx - px, qy - py)


def coordenadas_baricentricas(p1, p2, p3, q) -> tuple[float, float, float]:
    """λ1, λ2, λ3 de Q respecto al triángulo P1P2P3. Suman 1."""
    x1, y1 = float(p1[0]), float(p1[1])
    x2, y2 = float(p2[0]), float(p2[1])
    x3, y3 = float(p3[0]), float(p3[1])
    qx, qy = float(q[0]), float(q[1])
    den = (y2 - y3) * (x1 - x3) + (x3 - x2) * (y1 - y3)
    if abs(den) < 1e-12:
        raise ValueError("Los 3 puntos son colineales: no hay triángulo")
    lam1 = ((y2 - y3) * (qx - x3) + (x3 - x2) * (qy - y3)) / den
    lam2 = ((y3 - y1) * (qx - x3) + (x1 - x3) * (qy - y3)) / den
    lam3 = 1.0 - lam1 - lam2
    return float(lam1), float(lam2), float(lam3)


def factor_cola(distancia_norm: float, alpha: float = ALPHA_COLA) -> float:
    """1 / (1 + d_norm)^α. En d=0 vale 1, decrece como raíz, no se anula."""
    if distancia_norm < 0:
        raise ValueError("La distancia normalizada no puede ser negativa")
    if not 0 < alpha <= 1:
        raise ValueError("alpha debe estar en (0, 1]")
    return 1.0 / (1.0 + float(distancia_norm)) ** alpha


def ips_rango_3_puntos(puntos) -> dict:
    """Rango de los 3 puntos: min, max, media, área, centroide, perímetro."""
    if len(puntos) != 3:
        raise ValueError("Se necesitan exactamente 3 puntos")
    p1, p2, p3 = puntos
    valores = [float(p[2]) for p in puntos]
    area = area_triangulo(p1, p2, p3)
    if area <= 1e-12:
        raise ValueError("Los 3 puntos son colineales: no hay triángulo")
    lados = [
        math.hypot(float(p2[0]) - float(p1[0]), float(p2[1]) - float(p1[1])),
        math.hypot(float(p3[0]) - float(p2[0]), float(p3[1]) - float(p2[1])),
        math.hypot(float(p1[0]) - float(p3[0]), float(p1[1]) - float(p3[1])),
    ]
    return {
        "ips_min": min(valores),
        "ips_max": max(valores),
        "ips_media": sum(valores) / 3,
        "rango": max(valores) - min(valores),
        "area_triangulo": area,
        "centroide": centroide(p1, p2, p3),
        "perimetro": sum(lados),
        "lado_mayor": max(lados),
    }


def ips_triangular(puntos, q, alpha: float = ALPHA_COLA) -> dict:
    """Picha el IPS en Q con los 3 puntos, sin perder la cola.

    puntos: [(x1,y1,v1), (x2,y2,v2), (x3,y3,v3)]
    q: (x, y) donde se quiere el IPS.
    """
    if len(puntos) != 3:
        raise ValueError("Se necesitan exactamente 3 puntos")
    rango = ips_rango_3_puntos(puntos)
    p1, p2, p3 = puntos
    lam = coordenadas_baricentricas(p1, p2, p3, q)
    dentro = all(l >= -1e-9 for l in lam)
    valores = [float(p[2]) for p in puntos]
    ips_lineal = sum(l * v for l, v in zip(lam, valores))
    if dentro:
        distancia = 0.0
    else:
        distancia = min(
            _distancia_punto_segmento(q, p1, p2),
            _distancia_punto_segmento(q, p2, p3),
            _distancia_punto_segmento(q, p3, p1),
        )
    d_norm = distancia / rango["lado_mayor"] if rango["lado_mayor"] > 0 else 0.0
    factor = factor_cola(d_norm, alpha)
    ips = rango["ips_media"] + (ips_lineal - rango["ips_media"]) * factor
    return {
        "metodo": "PyPyRiPaU",
        "ips": float(ips),
        "ips_lineal": float(ips_lineal),
        "lambdas": lam,
        "dentro_del_triangulo": bool(dentro),
        "distancia": float(distancia),
        "distancia_norm": float(d_norm),
        "factor_cola": float(factor),
        "alpha_cola": float(alpha),
        "area_triangulo": rango["area_triangulo"],
        "centroide": rango["centroide"],
        "ips_min": rango["ips_min"],
        "ips_max": rango["ips_max"],
    }


def pichar_ips(puntos, q, alpha: float = ALPHA_COLA) -> dict:
    """Alias en el lenguaje de Christian: pichar el IPS es invitarlo a Q."""
    return ips_triangular(puntos, q, alpha=alpha)
