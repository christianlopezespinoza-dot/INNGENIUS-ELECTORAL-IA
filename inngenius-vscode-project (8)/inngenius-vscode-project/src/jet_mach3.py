"""Caso F — Jet supersónico Mach 3: BoTMaCHine - PIT SECTOR 9.

Fuente: imagen 'BoTMaCHine - MaTHGarage Architecture - PIT SECTOR 9',
guardada en assets/imagenes/04-botmachine-mathgarage-pit-sector-9.jpg
(compartida por Christian el 2026-12-02). Datos de la imagen,
sin inventar nada más:
  - self.mach = 3.0, HANGAR_MODE = ACTIVO, cooling = NOMINAL
  - fuel = 78%, Estado: OPERATIVO
  - Velocidad: MACH 3 — SUPERSÓNICA, Modo: DESPEGUE
  - 3 capas: Capa 1 MaTHGarage Engineer (ingeniería humana),
    Capa 2 MonKI.NnGeNiUs - La Voz (núcleo IA de voz),
    Capa 3 PIT SECTOR 9 - Acción (el jet)
  - LOGS: SIN ERRORES, SEGURIDAD: ACTIVA
  - La hora '23:47 UTC' de la imagen es la hora del panel, no
    un dato de vuelo: no se usa en ningún cálculo.

Modelo: crucero a Mach 3 constante. La imagen da la velocidad
de crucero, no la curva de despegue, así que v(t) = v es el
modelo, no una medición, y s(t) = v*t.
  Velocidad del sonido: a = 343 m/s (aire a 20 °C, valor
  estándar de libro; no está en la imagen, se dice de frente).
  v = 3 * 343 = 1029 m/s = 3704.4 km/h
  s(t) = 1029 * t,  s(60) = 61740 m = 61.74 km
  t para 100 km = 100000 / 1029 = 97.181730 s

Límites dichos de frente: sin la tasa de consumo en la imagen
no se calculan autonomía ni distancia máxima con el fuel del
78%: solo se reporta fuel restante (78 de 100) y consumido (22).
Sin la masa del jet tampoco se calculan fuerza ni energía
cinética. La comparación con el NEON GT (27.777778 m/s) es
solo de velocidades: 1029 / 27.777778 = 37.044 veces.
"""
from __future__ import annotations

# Datos de la imagen.
MACH = 3.0
FUEL_PORCIENTO = 78.0
CAPAS = 3

# Supuesto estándar, dicho de frente: no está en la imagen.
VELOCIDAD_SONIDO_MS = 343.0  # m/s, aire a 20 °C
VELOCIDAD_SONIDO_MS_15C = 340.3  # m/s, aire a 15 °C (sensibilidad)


def mach_a_ms(mach: float, a_sonido: float = VELOCIDAD_SONIDO_MS) -> float:
    """Mach a m/s: v = Mach * a, con a la velocidad del sonido."""
    if mach < 0:
        raise ValueError("mach debe ser >= 0")
    if a_sonido <= 0:
        raise ValueError("a_sonido debe ser > 0")
    return float(mach) * float(a_sonido)


def ms_a_kmh(v_ms: float) -> float:
    """m/s a km/h: multiplica por 3.6."""
    return float(v_ms) * 3.6


def velocidad_jet(mach: float = MACH) -> float:
    """Velocidad de crucero del jet a Mach 3: 1029 m/s."""
    return mach_a_ms(mach)


def velocidad(t: float, v: float | None = None) -> float:
    """v(t) = v constante en m/s, con v del jet si no se da otra."""
    if t < 0:
        raise ValueError("t debe ser >= 0")
    v = velocidad_jet() if v is None else float(v)
    if v < 0:
        raise ValueError("v debe ser >= 0")
    return v


def distancia(t: float, v: float | None = None) -> float:
    """s(t) = v*t en m, con v del jet si no se da otra."""
    if t < 0:
        raise ValueError("t debe ser >= 0")
    v = velocidad_jet() if v is None else float(v)
    return v * float(t)


def tiempo_a_distancia(dist_m: float, v: float | None = None) -> float:
    """Tiempo en s para recorrer dist_m con velocidad constante."""
    if dist_m < 0:
        raise ValueError("distancia debe ser >= 0")
    v = velocidad_jet() if v is None else float(v)
    if v <= 0:
        raise ValueError("v debe ser > 0")
    return float(dist_m) / v


def fuel_restante(fuel: float = FUEL_PORCIENTO) -> float:
    """Fuel restante en % (de 100). Dato de la imagen: 78%."""
    if not 0 <= fuel <= 100:
        raise ValueError("fuel debe estar en [0, 100]")
    return float(fuel)


def fuel_consumido(fuel: float = FUEL_PORCIENTO) -> float:
    """Fuel consumido en %: 100 - fuel restante = 22%."""
    return 100.0 - fuel_restante(fuel)


def resumen_jet() -> dict:
    """Todos los números del caso, en un dict."""
    v = velocidad_jet()
    return {
        "mach": MACH,
        "a_sonido_ms": VELOCIDAD_SONIDO_MS,
        "v_ms": v,
        "v_kmh": ms_a_kmh(v),
        "v_15c_ms": mach_a_ms(MACH, VELOCIDAD_SONIDO_MS_15C),
        "v_15c_kmh": ms_a_kmh(mach_a_ms(MACH, VELOCIDAD_SONIDO_MS_15C)),
        "s_10s_m": distancia(10.0, v),
        "s_30s_m": distancia(30.0, v),
        "s_60s_m": distancia(60.0, v),
        "s_60s_km": distancia(60.0, v) / 1000.0,
        "t_1km_s": tiempo_a_distancia(1000.0, v),
        "t_10km_s": tiempo_a_distancia(10000.0, v),
        "t_100km_s": tiempo_a_distancia(100000.0, v),
        "veces_neon_gt": v / 27.777778,
        "fuel_restante": fuel_restante(),
        "fuel_consumido": fuel_consumido(),
        "capas": CAPAS,
    }
