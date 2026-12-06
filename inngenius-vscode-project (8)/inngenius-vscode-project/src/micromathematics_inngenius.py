"""Caso M — microMathematics INNGENIUS, la versión completa.

Fuente: microMathematics Plus v2.23.3, Mikhail Kulesh, manual en
español (12 págs.), ``docs/microMathematics-v2.23.3-es.pdf``.
Lo que ya existía en INNGENIUS era solo la plantilla de 5 pasos
(``src/graficas_micromathematics.py`` y ``docs/HOJA_TRABAJO_-
MICROMATHEMATICS.md``): intervalo, función, tabla, análisis y
proyección. Este caso programa el resto del manual, sección por
sección, como una hoja de trabajo en Python — la versión INNGENIUS
de la app, sin Android y sin matplotlib (SVG + CSV, como siempre):

  §1.2.1 Constante: pi, e, complejos z = 5 + 3i.
  §1.2.2 Unidades: m, km/hr, grados/minutos/segundos, kg·m/s².
  §1.2.3 Intervalo: reutilizado de ``graficas_micromathematics``.
  §1.2.4 Función: de 1 y de 2 argumentos.
  §1.2.5 Matriz: por índice, con 0 por defecto y NaN fuera de rango.
  §1.3 Vista de resultados: número, o vector (primeros 6 + último).
  §1.4 Gráfico de funciones: §2, f, g y h en [-30, 30].
  §1.5 Gráfica 3D: §4, F(x, y) y R(x, y), y la superficie por matrices.
  §1.6/1.7 Texto e imagen: en la hoja, como objetos con nombre
          (el texto es texto; la imagen es su ruta + tamaño).
  §3 Polar: caracol y arce japonés, con x = r·cos(f), y = r·sin(f).
  §5.1 Taylor del coseno: reutilizado (ya estaba en la plantilla).
  §5.2 Serie de binomios: (1 + x)^α.
  §5.3 Integrales por Simpson: reutilizado; ejemplo del manual
       ∫₀^{3π/2} 2·cos(2x/9) dx = 9·√3/2 = 7.794228634.
  §6.2 Icono de la app: la curva polar que genera el icono.

Lectura honesta de dos fórmulas del §4: el PDF pierde los
superíndices al extraer el texto, así que la lectura INNGENIUS es
explícita y queda escrita aquí, no escondida:
  F(x, y) := sin(3·x²)·cos(y²)
  R(x, y) := sin(5·x²·(y − x))
y la superficie por matrices usa F(n, m) = sin(xn + 0.1·ym) /
(0.15 + rn,m) + tn,m/10, con tn,m como en el manual.

Controles, estilo Fuenlabrada (todos verificados en los tests):
  - |5 + 3i| = 5.830951895; 45°30'15" = 45.504166667°.
  - Matriz del manual: M(5, 10) = -1.39106, M(10, 5) = -1.92467.
  - §2: f(0) = 25, g(0) = 1, h(0) = 1; f(30) = 17.785045.
  - Caracol: r1(0) = 1.1, r(1) = 0.261341; icono: s(0) = 4, r(0) = 3.6.
  - 3D: F(0, 0) = 0, F(1, 0) = sin(3) = 0.141120008;
    superficie en el centro (n = m = 50) = 0 exacto.
  - Binomio α = 2, N = 2: (1 + 3)² = 16 exacto.
  - Integral del manual por Simpson (301 puntos): error 6.4e-12.

Límites: no se programa la app de Android (edición táctil,
deshacer, exportar a LaTeX/imagen desde la app) ni la gráfica 3D
interactiva con rotación: la 3D sale como mapa de calor SVG.
El ``random(2)`` del arce japonés no es reproducible por sí solo:
en ``r_arce`` el ruido se pasa como argumento (0 por defecto) y
el ejemplo lo genera con semilla fija.
"""
from __future__ import annotations

import math
import random
from dataclasses import dataclass, field

import numpy as np

from graficas_micromathematics import (
    error_taylor_cos,
    integral_simpson,
    intervalo,
    taylor_cos,
)

__all__ = [
    "PI",
    "E",
    "Cantidad",
    "Hoja",
    "Matriz1D",
    "Matriz2D",
    "angulo_dms",
    "arce_s1",
    "arce_s2",
    "binomio_exacta",
    "convertir",
    "curva_polar",
    "f_grafica",
    "funcion_3d_f",
    "funcion_3d_r",
    "g_grafica",
    "graficar_mapa_calor_svg",
    "h_grafica",
    "integral_manual",
    "integral_manual_exacta",
    "integral_manual_simpson",
    "matriz_manual_m",
    "matriz_r_manual",
    "polar_a_cartesiano",
    "punto_icono",
    "r_arce",
    "r_caracol",
    "r_icono",
    "r1_caracol",
    "r2_caracol",
    "resumen_vector",
    "s_icono",
    "serie_binomio",
    "superficie_matrices",
    "vista_resultados",
]

# ---------------------------------------------------------------- §1.2.1
PI = math.pi
E = math.e


def numero_complejo(real: float, imaginaria: float) -> complex:
    """z = real + imaginaria·i, como ``z := 5 + 3i`` del manual."""
    return complex(real, imaginaria)


# ---------------------------------------------------------------- §1.2.2
# factor a la unidad base de su magnitud: longitud -> m, tiempo -> s,
# masa -> kg, ángulo -> grado. Velocidad y área se derivan de ellas.
_FACTORES = {
    "mm": ("longitud", 0.001),
    "cm": ("longitud", 0.01),
    "m": ("longitud", 1.0),
    "km": ("longitud", 1000.0),
    "s": ("tiempo", 1.0),
    "min": ("tiempo", 60.0),
    "hr": ("tiempo", 3600.0),
    "h": ("tiempo", 3600.0),
    "g": ("masa", 0.001),
    "kg": ("masa", 1.0),
    "m/s": ("velocidad", 1.0),
    "km/hr": ("velocidad", 1000.0 / 3600.0),
    "km/h": ("velocidad", 1000.0 / 3600.0),
    "m2": ("area", 1.0),
    "cm2": ("area", 0.0001),
    "km2": ("area", 1_000_000.0),
    "°": ("angulo", 1.0),
    "deg": ("angulo", 1.0),
    "rad": ("angulo", 180.0 / math.pi),
}


def angulo_dms(grados: float, minutos: float = 0.0, segundos: float = 0.0) -> float:
    """45° 30' 15" -> 45.504166667°. Manual §1.2.2: α := 45° + 30' + 15''."""
    if minutos < 0 or minutos >= 60 or segundos < 0 or segundos >= 60:
        raise ValueError("minutos y segundos deben estar en [0, 60)")
    return float(grados) + float(minutos) / 60.0 + float(segundos) / 3600.0


def convertir(valor: float, origen: str, destino: str) -> float:
    """Convierte entre unidades de la misma magnitud.

    Ejemplos del manual: 10 km/hr = 2.777777778 m/s; 10 m = 1000 cm.
    Unidades desconocidas, o de magnitudes distintas, dan ValueError.
    """
    if origen not in _FACTORES or destino not in _FACTORES:
        raise ValueError(f"Unidad desconocida: {origen!r} o {destino!r}")
    mag_o, f_o = _FACTORES[origen]
    mag_d, f_d = _FACTORES[destino]
    if mag_o != mag_d:
        raise ValueError(f"{origen!r} ({mag_o}) y {destino!r} ({mag_d}) no son la misma magnitud")
    return float(valor) * f_o / f_d


@dataclass
class Cantidad:
    """Un valor con su unidad, como ``r := 10 m`` o ``v := 10 km/hr``."""

    valor: float
    unidad: str

    def a(self, nueva_unidad: str) -> "Cantidad":
        """La misma cantidad en otra unidad (misma magnitud)."""
        return Cantidad(convertir(self.valor, self.unidad, nueva_unidad), nueva_unidad)


# ---------------------------------------------------------------- §1.2.5
def _indice_valido(indice, limite: int) -> bool:
    if isinstance(indice, complex):
        return False
    if isinstance(indice, float) and not indice.is_integer():
        return False
    if isinstance(indice, bool):
        return False
    return 0 <= int(indice) < limite


@dataclass
class Matriz1D:
    """Matriz por índice, manual §1.2.5: lo no asignado es 0.

    Acceder con índice complejo, negativo o mayor que el límite
    devuelve NaN, como en el manual (M(10i, 100) = NaN).
    """

    tamano: int
    datos: dict[int, float] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if self.tamano < 1:
            raise ValueError("tamano debe ser >= 1")

    def asignar(self, indice: int, valor: float) -> None:
        if not _indice_valido(indice, self.tamano):
            raise ValueError(f"Índice {indice!r} fuera de [0, {self.tamano})")
        self.datos[int(indice)] = float(valor)

    def __getitem__(self, indice) -> float:
        if not _indice_valido(indice, self.tamano):
            return float("nan")
        return float(self.datos.get(int(indice), 0.0))

    def vector(self) -> list[float]:
        """Todos los elementos, en orden: [r0, r1, ..., r(tamano-1)]."""
        return [self[i] for i in range(self.tamano)]


def matriz_r_manual() -> Matriz1D:
    """El ejemplo del manual §1.2.5: r0 := 5, r3 := 6, r2 := -4.

    Con idx := [0, 1 .. 3], r(idx) = [5.0, 0.0, -4.0, 6.0].
    """
    r = Matriz1D(tamano=4)
    r.asignar(0, 5)
    r.asignar(3, 6)
    r.asignar(2, -4)
    return r


@dataclass
class Matriz2D:
    """Matriz de dos intervalos, manual §1.2.5: M(k, m) con k, m enteros.

    k_max y m_max son inclusivos: k en [0, k_max], m en [0, m_max].
    Fuera de rango, negativo o complejo -> NaN.
    """

    funcion: object
    k_max: int
    m_max: int

    def __getitem__(self, indices) -> float:
        k, m = indices
        if not _indice_valido(k, self.k_max + 1) or not _indice_valido(m, self.m_max + 1):
            return float("nan")
        return float(self.funcion(int(k), int(m)))


def matriz_manual_m() -> Matriz2D:
    """M(k, m) := sin(k/10)² − 3·|cos(m/10)|, k en [0, 100], m en [0, 200].

    Controles del manual: M(5, 10) = -1.39106, M(10, 5) = -1.92467.
    """
    return Matriz2D(
        funcion=lambda k, m: math.sin(k / 10) ** 2 - 3 * abs(math.cos(m / 10)),
        k_max=100,
        m_max=200,
    )


# ---------------------------------------------------------------- §1.3
def resumen_vector(valores) -> dict:
    """Vista de resultados de un vector, manual §1.3.

    Solo se muestran los primeros 6 y el último elemento; el resto
    está en Detalles (aquí, en ``todos``).
    """
    vals = [float(v) for v in valores]
    if not vals:
        raise ValueError("El vector no puede estar vacío")
    return {
        "n": len(vals),
        "primeros": vals[:6],
        "ultimo": vals[-1],
        "todos": vals,
    }


def vista_resultados(expresion, xs=None):
    """Vista de resultados: un número, o un vector si hay intervalo.

    ``expresion`` puede ser un número/complejo, o una función de x;
    con ``xs`` (un intervalo) devuelve el resumen del vector.
    Sin intervalo, el resultado es solo el número, como en §1.3.
    """
    if xs is None:
        if callable(expresion):
            raise ValueError("Sin intervalo, la expresión debe ser un número, no una función")
        return expresion
    ys = [float(expresion(float(x))) for x in xs] if callable(expresion) else [float(v) for v in expresion]
    return resumen_vector(ys)


# ---------------------------------------------------------------- §2
def f_grafica(x: float) -> float:
    """§2: f(x) := 25 + 10·sin(√|x|). En x = 0 da 25; en x = 30, 17.785045."""
    return 25 + 10 * math.sin(math.sqrt(abs(x)))


def g_grafica(x: float) -> float:
    """§2: g(x) := e^{|x|/15}. En x = 0 da 1; en x = 30, 7.389056."""
    return math.exp(abs(x) / 15)


def h_grafica(x: float) -> float:
    """§2: h(x) := min(f(x), g(x)). En [−30, 30] es g, porque g < f ahí."""
    return min(f_grafica(x), g_grafica(x))


# ---------------------------------------------------------------- §3 polar
def polar_a_cartesiano(r: float, f: float) -> tuple[float, float]:
    """(r, f) -> (x, y) = (r·cos f, r·sin f), como en el §3."""
    return (float(r) * math.cos(f), float(r) * math.sin(f))


def curva_polar(fs, r_func) -> tuple[np.ndarray, np.ndarray]:
    """Una curva polar completa, ya en cartesianas, lista para graficar."""
    fs = np.asarray(fs, dtype=float)
    rs = np.array([float(r_func(float(f))) for f in fs])
    xs = rs * np.cos(fs)
    ys = rs * np.sin(fs)
    return xs, ys


# Caracol, §3.1: A := 1.1, B := 1.271, q := 2.
_A_CARACOL = 1.1
_B_CARACOL = 1.271
_Q_CARACOL = 2


def r1_caracol(f: float) -> float:
    """r1(f) := A + 2·sin(B·f)^q. En f = 0 da 1.1; en f = 1, 2.925566."""
    return _A_CARACOL + 2 * math.sin(_B_CARACOL * f) ** _Q_CARACOL


def r2_caracol(f: float) -> float:
    """r2(f) := A + 2·sin(B·f + r1(f))^q. En f = 0 da 2.688501."""
    return _A_CARACOL + 2 * math.sin(_B_CARACOL * f + r1_caracol(f)) ** _Q_CARACOL


def r_caracol(f: float) -> float:
    """r(f) := r2(f)·floor(f)/10. En f = 1 da 0.261341; en f < 1 da 0."""
    return r2_caracol(f) * math.floor(f) / 10


# Arce japonés, §3.2.
def arce_s1(f: float) -> float:
    """s1(f) := (1 + sin f)·(1 − 0.9·|sin(4f)|). En f = 0 da 1."""
    return (1 + math.sin(f)) * (1 - 0.9 * abs(math.sin(4 * f)))


def arce_s2(f: float) -> float:
    """s2(f) := 0.9 + 0.05·cos(200f). En f = 0 da 0.95."""
    return 0.9 + 0.05 * math.cos(200 * f)


def r_arce(f: float, ruido: float = 0.0) -> float:
    """r(f) := floor(f)·s1(f)·s2(f) + random(2) − 1.

    ``ruido`` es el valor de ``random(2) − 1`` (en [−1, 1)): por
    defecto 0, para que el resultado sea reproducible; el ejemplo
    lo genera con semilla fija. En f = 0 da 0 con cualquier ruido.
    """
    return math.floor(f) * arce_s1(f) * arce_s2(f) + float(ruido)


# ---------------------------------------------------------------- §6.2 icono
def s_icono(f: float) -> float:
    """s(f) := 4 + sin(5f) + sin(10·f²) + sin(60·f⁶). En f = 0 da 4."""
    return 4 + math.sin(5 * f) + math.sin(10 * f**2) + math.sin(60 * f**6)


def r_icono(f: float) -> float:
    """r(f) := 0.9·(1 + f/50)·s(f). En f = 0 da 3.6."""
    return 0.9 * (1 + f / 50) * s_icono(f)


def punto_icono(f: float) -> tuple[float, float]:
    """Punto (x, y) del icono en el ángulo f. En f = 0 es (3.6, 0)."""
    return polar_a_cartesiano(r_icono(f), f)


# ---------------------------------------------------------------- §4 3D
def funcion_3d_f(x: float, y: float) -> float:
    """F(x, y) := sin(3·x²)·cos(y²). En (0, 0) da 0; en (1, 0), sin(3)."""
    return math.sin(3 * x**2) * math.cos(y**2)


def funcion_3d_r(x: float, y: float) -> float:
    """R(x, y) := sin(5·x²·(y − x)). En (1, 1) da 0; en (1, 2), -0.958924."""
    return math.sin(5 * x**2 * (y - x))


def superficie_matrices(
    n: int = 100,
    m: int = 100,
    x1: float = -15.0,
    x2: float = 15.0,
    y1: float = -15.0,
    y2: float = 15.0,
) -> dict:
    """Superficie del §4 por matrices, con N = M = 100 por defecto.

    xn := (x1 + (x2−x1)·n/N)², ym igual en y;
    rn,m := 0.04·xn + 0.02·ym;
    tn,m := (xn + 0.05·ym)·exp(1 − rn,m);
    Fn,m := sin(xn + 0.1·ym)/(0.15 + rn,m) + tn,m/10.
    En el centro (n = m = 50) xn = ym = 0, así que F = 0 exacto.
    """
    if n < 1 or m < 1:
        raise ValueError("n y m deben ser >= 1")
    xn = np.array([(x1 + (x2 - x1) * i / n) ** 2 for i in range(n + 1)])
    ym = np.array([(y1 + (y2 - y1) * j / m) ** 2 for j in range(m + 1)])
    # r[i, j] y F[i, j]: i es n (x), j es m (y).
    r = 0.04 * xn[:, None] + 0.02 * ym[None, :]
    t = (xn[:, None] + 0.05 * ym[None, :]) * np.exp(1 - r)
    f = np.sin(xn[:, None] + 0.1 * ym[None, :]) / (0.15 + r) + t / 10
    return {"xn": xn, "ym": ym, "r": r, "t": t, "F": f, "n": n, "m": m}


def graficar_mapa_calor_svg(ruta, xs, ys, valores, titulo: str) -> object:
    """Mapa de calor SVG de una función de 2 variables (la 3D del §4).

    ``valores`` es una matriz con valores[i, j], i para xs, j para ys.
    El color va de azul INNGENIUS (#2563eb, mínimo) a rosa (#db2777,
    máximo), en la misma paleta de la plantilla de gráficas.
    """
    from pathlib import Path

    xs = np.asarray(xs, dtype=float)
    ys = np.asarray(ys, dtype=float)
    z = np.asarray(valores, dtype=float)
    ruta = Path(ruta)
    ruta.parent.mkdir(parents=True, exist_ok=True)
    ancho, alto = 900, 560
    ml, mr, mt, mb = 70, 20, 46, 54
    w, h = ancho - ml - mr, alto - mt - mb
    v_min, v_max = float(z.min()), float(z.max())
    rango = (v_max - v_min) or 1.0
    bajo = (37, 99, 235)  # #2563eb
    alto_c = (219, 39, 119)  # #db2777

    def color(v: float) -> str:
        t = (float(v) - v_min) / rango
        r, g, b = (round(bajo[k] + (alto_c[k] - bajo[k]) * t) for k in range(3))
        return f"rgb({r},{g},{b})"

    partes: list[str] = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{ancho}" height="{alto}" '
        f'viewBox="0 0 {ancho} {alto}" font-family="Arial, sans-serif">',
        '<rect width="100%" height="100%" fill="white"/>',
        f'<text x="{ancho/2}" y="28" text-anchor="middle" font-size="18" font-weight="bold">{titulo}</text>',
    ]
    nx, ny = len(xs), len(ys)
    for i in range(nx):
        for j in range(ny):
            x0 = ml + w * i / nx
            y0 = mt + h * (1 - (j + 1) / ny)
            partes.append(
                f'<rect x="{x0:.1f}" y="{y0:.1f}" width="{w/nx:.1f}" height="{h/ny:.1f}" fill="{color(z[i, j])}"/>'
            )
    partes.append(f'<text x="{ml}" y="{mt+h+20}" font-size="11" fill="#374151">x: {xs[0]:.1f} a {xs[-1]:.1f}</text>')
    partes.append(f'<text x="{ml}" y="{mt+h+38}" font-size="11" fill="#374151">y: {ys[0]:.1f} a {ys[-1]:.1f} | min {v_min:.3f} | max {v_max:.3f}</text>')
    partes.append("</svg>")
    ruta.write_text("\n".join(partes), encoding="utf-8")
    return ruta


# ---------------------------------------------------------------- §5.2 / §5.3
def serie_binomio(x: float, alpha: float, n_terminos: int) -> float:
    """Serie de binomios, §5.2: Tf(x, α, N) = Σ Π (α−k+1)/k · xⁿ.

    n_terminos es N (incluye n = 0). Con α = 2 y N >= 2 es exacta:
    (1 + x)² = 1 + 2x + x².
    """
    if n_terminos < 0:
        raise ValueError("N debe ser >= 0")
    total = 0.0
    for n in range(n_terminos + 1):
        coef = 1.0
        for k in range(1, n + 1):
            coef *= (alpha - k + 1) / k
        total += coef * x**n
    return total


def binomio_exacta(x: float, alpha: float) -> float:
    """f(x, α) := (1 + x)^α, la función que aproxima la serie."""
    return (1 + x) ** alpha


def integral_manual(x: float) -> float:
    """Integrando del §5.3, lectura INNGENIUS: 2·cos(2x/9)."""
    return 2 * math.cos(2 * x / 9)


def integral_manual_exacta() -> float:
    """∫₀^{3π/2} 2·cos(2x/9) dx = 9·sin(π/3) = 9·√3/2 = 7.794228634."""
    return 9 * math.sqrt(3) / 2


def integral_manual_simpson(n_puntos: int = 301) -> float:
    """La misma integral por Simpson, como en el manual §5.3."""
    xs = intervalo(0, 3 * math.pi / 2, n_puntos)
    ys = np.array([integral_manual(float(x)) for x in xs])
    return integral_simpson(ys, float(xs[1] - xs[0]))


# ---------------------------------------------------------------- Hoja
@dataclass
class Hoja:
    """Una hoja de trabajo microMathematics, versión INNGENIUS.

    Guarda ecuaciones en orden: constantes, intervalos, funciones,
    matrices, texto e imágenes (estas dos últimas como objetos con
    nombre, sin cálculo). ``calcular`` es la vista de resultados.
    """

    constantes: dict = field(default_factory=dict)
    intervalos: dict = field(default_factory=dict)
    funciones: dict = field(default_factory=dict)
    matrices: dict = field(default_factory=dict)
    textos: dict = field(default_factory=dict)
    imagenes: dict = field(default_factory=dict)

    def definir_constante(self, nombre: str, valor, unidad: str | None = None):
        """N := 200, o r := 10 m. Devuelve el valor (o la Cantidad)."""
        guardado = Cantidad(float(valor), unidad) if unidad else valor
        self.constantes[nombre] = guardado
        return guardado

    def definir_intervalo(self, nombre: str, x1: float, x2: float, n: int = 300):
        """x := [x1, x1 + (x2−x1)/N .. x2], manual §1.2.3."""
        xs = intervalo(x1, x2, n)
        self.intervalos[nombre] = xs
        return xs

    def definir_funcion(self, nombre: str, funcion):
        """f(x) := ..., manual §1.2.4. La función es un callable."""
        self.funciones[nombre] = funcion
        return funcion

    def definir_matriz(self, nombre: str, matriz):
        """Una Matriz1D o Matriz2D con nombre, manual §1.2.5."""
        self.matrices[nombre] = matriz
        return matriz

    def agregar_texto(self, nombre: str, texto: str):
        """Fragmento de texto, §1.6."""
        self.textos[nombre] = texto
        return texto

    def agregar_imagen(self, nombre: str, ruta: str, ancho: int | None = None, alto: int | None = None):
        """Imagen, §1.7: se guarda su ruta y tamaño, no se incrusta."""
        info = {"ruta": ruta, "ancho": ancho, "alto": alto}
        self.imagenes[nombre] = info
        return info

    def valor(self, nombre: str):
        """El valor guardado de una constante, intervalo o función."""
        for tabla in (self.constantes, self.intervalos, self.funciones, self.matrices):
            if nombre in tabla:
                return tabla[nombre]
        raise KeyError(f"No hay nada llamado {nombre!r} en la hoja")

    def calcular(self, nombre_funcion: str, nombre_intervalo: str):
        """Vista de resultados de f(x) sobre un intervalo guardado."""
        return vista_resultados(
            self.funciones[nombre_funcion], self.intervalos[nombre_intervalo]
        )


def resumen_caso_m() -> dict:
    """Todos los números de control del Caso M, en un solo dict."""
    m = matriz_manual_m()
    r = matriz_r_manual()
    return {
        "complejo_modulo": abs(numero_complejo(5, 3)),
        "angulo_dms": angulo_dms(45, 30, 15),
        "velocidad_km_hr_a_m_s": convertir(10, "km/hr", "m/s"),
        "matriz_m_5_10": m[5, 10],
        "matriz_m_10_5": m[10, 5],
        "matriz_r_vector": r.vector(),
        "f_0": f_grafica(0),
        "g_0": g_grafica(0),
        "h_0": h_grafica(0),
        "f_30": f_grafica(30),
        "caracol_r1_0": r1_caracol(0),
        "caracol_r_1": r_caracol(1),
        "arce_s1_0": arce_s1(0),
        "icono_s_0": s_icono(0),
        "icono_r_0": r_icono(0),
        "f3d_1_0": funcion_3d_f(1, 0),
        "superficie_centro": float(superficie_matrices(100, 100)["F"][50, 50]),
        "binomio_2_3": serie_binomio(3, 2, 2),
        "integral_exacta": integral_manual_exacta(),
        "integral_simpson": integral_manual_simpson(),
        "taylor_cos_error_1_5": error_taylor_cos(1.0, 5),
        "taylor_cos_1_5": taylor_cos(1.0, 5),
    }
