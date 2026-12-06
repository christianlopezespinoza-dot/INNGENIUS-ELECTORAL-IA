"""Caso E — NEON GT CONCEPT: 0-100 km/h en 1.8 s.

Fuente: imagen 'NEON GT CONCEPT — Hyper Future', guardada en
assets/imagenes/03-neon-gt-concept.jpg (compartida por Christian
el 2026-12-02). Datos de la imagen, sin inventar nada más:
  - ~1200 HP, eléctrico quad-motor
  - 0-100 km/h en 1.8 s
  - 4620 mm de largo, 2100 mm de ancho, 1080 mm de alto
  - levitación magnética (sin números en la imagen: no se calcula)

Modelo: aceleración constante, que es la aceleración media
entre 0 y 100 km/h. La imagen solo da el tiempo 0-100, no la
curva real, así que v(t) = a*t es el modelo, no una medición.
  v_final = 100 km/h = 27.777778 m/s
  a = v_final / 1.8 = 15.432099 m/s^2 = 1.5731 g (g = 9.81 m/s^2)
  s(t) = (1/2) * a * t^2,  s(1.8) = 25.0 m exactos

Límite dicho de frente: sin la masa del auto en la imagen no
se calculan fuerza (F = m*a) ni energía cinética (E = 1/2 m v^2).
Potencia: 1 HP métrico = 735.49875 W; 1200 HP = 882.60 kW.
Con HP imperial (745.699872 W) serían 894.84 kW: la imagen
dice '~1200 HP', así que la potencia es aproximada.
"""
from __future__ import annotations

# Datos de la imagen.
V_FINAL_KMH = 100.0
T_0_100 = 1.8  # s
POTENCIA_HP = 1200.0
LARGO_MM = 4620.0
ANCHO_MM = 2100.0
ALTO_MM = 1080.0

G = 9.81  # m/s^2, valor estándar de Fuenlabrada
W_POR_HP_METRICO = 735.49875
W_POR_HP_IMPERIAL = 745.699872


def kmh_a_ms(v_kmh: float) -> float:
    """km/h a m/s: divide entre 3.6."""
    return float(v_kmh) / 3.6


def ms_a_kmh(v_ms: float) -> float:
    """m/s a km/h: multiplica por 3.6."""
    return float(v_ms) * 3.6


def aceleracion_media(v_final_ms: float, t: float) -> float:
    """a = v / t, aceleración media (constante) en m/s^2."""
    if t <= 0:
        raise ValueError("t debe ser > 0")
    if v_final_ms < 0:
        raise ValueError("v_final debe ser >= 0")
    return float(v_final_ms) / float(t)


def aceleracion_neon() -> float:
    """Aceleración media del NEON GT: 100 km/h en 1.8 s."""
    return aceleracion_media(kmh_a_ms(V_FINAL_KMH), T_0_100)


def velocidad(t: float, a: float | None = None) -> float:
    """v(t) = a*t en m/s, con a del NEON GT si no se da otra."""
    if t < 0:
        raise ValueError("t debe ser >= 0")
    a = aceleracion_neon() if a is None else float(a)
    return a * float(t)


def distancia(t: float, a: float | None = None) -> float:
    """s(t) = (1/2)*a*t^2 en m, con a del NEON GT si no se da otra."""
    if t < 0:
        raise ValueError("t debe ser >= 0")
    a = aceleracion_neon() if a is None else float(a)
    return 0.5 * a * float(t) ** 2


def tiempo_a_velocidad(v_kmh: float, a: float | None = None) -> float:
    """Tiempo en s para llegar a v_kmh con aceleración constante."""
    if v_kmh < 0:
        raise ValueError("v debe ser >= 0")
    a = aceleracion_neon() if a is None else float(a)
    if a <= 0:
        raise ValueError("a debe ser > 0")
    return kmh_a_ms(v_kmh) / a


def hp_a_kw(hp: float, watts_por_hp: float = W_POR_HP_METRICO) -> float:
    """HP a kW. Por defecto HP métrico (735.49875 W)."""
    if hp < 0:
        raise ValueError("hp debe ser >= 0")
    return float(hp) * float(watts_por_hp) / 1000.0


def huella_m2() -> float:
    """Área de la huella (largo x ancho) en m^2."""
    return (LARGO_MM / 1000.0) * (ANCHO_MM / 1000.0)


def resumen_neon() -> dict:
    """Todos los números del caso, en un dict."""
    a = aceleracion_neon()
    return {
        "v_final_ms": kmh_a_ms(V_FINAL_KMH),
        "v_final_kmh": V_FINAL_KMH,
        "t_0_100_s": T_0_100,
        "a_ms2": a,
        "a_g": a / G,
        "distancia_0_100_m": distancia(T_0_100, a),
        "v_1s_ms": velocidad(1.0, a),
        "v_1s_kmh": ms_a_kmh(velocidad(1.0, a)),
        "s_1s_m": distancia(1.0, a),
        "t_60_kmh_s": tiempo_a_velocidad(60.0, a),
        "potencia_kw_metrica": hp_a_kw(POTENCIA_HP),
        "potencia_kw_imperial": hp_a_kw(POTENCIA_HP, W_POR_HP_IMPERIAL),
        "huella_m2": huella_m2(),
        "largo_ancho": LARGO_MM / ANCHO_MM,
    }
