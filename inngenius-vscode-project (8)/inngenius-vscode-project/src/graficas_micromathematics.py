"""Gráficas estándar INNGENIUS, basadas en la hoja de trabajo de microMathematics Plus 2.23.3.

Plantilla en 5 pasos, siempre igual — igual que en microMathematics:
  1. Intervalo:  x := [x1, x1 + (x2 - x1) / N .. x2]
  2. Función:    f(x) := ...
  3. Tabla:      vista de resultados con x, f(x)
  4. Análisis:   mínimo, máximo, media, integral por Simpson, derivada numérica
  5. Proyección: ajuste lineal y cuadrático por mínimos cuadrados, R² y pronóstico

No necesita matplotlib: la gráfica estándar se exporta como SVG, que se abre
en el navegador o en VS Code, y la tabla como CSV.

Referencia: microMathematics Plus v2.23.3, Mikhail Kulesh, manual en español.
Secciones usadas: 1.2.3 Intervalo, 1.2.4 Función, 1.3 Vista de resultados,
1.4 Gráfico de funciones, 5.1 Serie de Taylor, 5.3 Integrales (Simpson).
"""
from __future__ import annotations

import csv
import math
from pathlib import Path

import numpy as np

# Paleta estándar INNGENIUS — siempre los mismos colores, en ese orden.
COLORES = ["#2563eb", "#db2777", "#059669", "#d97706", "#7c3aed"]
COLOR_PROYECCION = "#0ea5e9"


def intervalo(x1: float, x2: float, n: int = 300) -> np.ndarray:
    """Intervalo equidistante, como en microMathematics: x := [x1, x1+dx..x2].

    n es el número de puntos. Debe ser >= 2 y x2 > x1.
    """
    if n < 2:
        raise ValueError("N debe ser >= 2")
    if not x2 > x1:
        raise ValueError("x2 debe ser mayor que x1")
    return np.linspace(x1, x2, n)


def tabla(funcion, xs: np.ndarray) -> list[tuple[float, float]]:
    """Vista de resultados: lista de (x, f(x))."""
    return [(float(x), float(funcion(x))) for x in xs]


def integral_simpson(ys: np.ndarray, dx: float) -> float:
    """Integral definida por el método de Simpson, como en el manual §5.3.

    Simpson compuesto. Si el número de intervalos es impar, el último
    intervalo se calcula con la regla del trapecio para no perder el punto.
    """
    ys = np.asarray(ys, dtype=float)
    if len(ys) < 3:
        raise ValueError("Simpson necesita al menos 3 puntos")
    n_intervalos = len(ys) - 1
    if n_intervalos % 2 == 0:
        # Par: Simpson puro.
        s = ys[0] + ys[-1] + 4 * ys[1:-1:2].sum() + 2 * ys[2:-1:2].sum()
        return float(s * dx / 3)
    # Impar: Simpson hasta el penúltimo punto + trapecio en el último.
    s = ys[0] + ys[-2] + 4 * ys[1:-2:2].sum() + 2 * ys[2:-2:2].sum()
    return float(s * dx / 3 + (ys[-2] + ys[-1]) * dx / 2)


def derivada_numerica(funcion, x: float, h: float = 1e-5) -> float:
    """f'(x) por diferencia central: (f(x+h) - f(x-h)) / (2h)."""
    return float((funcion(x + h) - funcion(x - h)) / (2 * h))


def analizar(xs: np.ndarray, ys: np.ndarray) -> dict:
    """Análisis estándar de una serie: mínimo, máximo, media e integral."""
    xs = np.asarray(xs, dtype=float)
    ys = np.asarray(ys, dtype=float)
    if len(xs) != len(ys) or len(xs) < 3:
        raise ValueError("xs e ys deben tener la misma longitud, >= 3")
    dx = float(xs[1] - xs[0])
    i_min = int(np.argmin(ys))
    i_max = int(np.argmax(ys))
    return {
        "n": len(xs),
        "x_min": float(xs[0]),
        "x_max": float(xs[-1]),
        "y_min": float(ys[i_min]),
        "x_en_y_min": float(xs[i_min]),
        "y_max": float(ys[i_max]),
        "x_en_y_max": float(xs[i_max]),
        "media": float(np.mean(ys)),
        "integral_simpson": integral_simpson(ys, dx),
    }


def taylor_cos(x: float, n_terminos: int) -> float:
    """Serie de Taylor del coseno, manual §5.1: sum((-1)^n * x^(2n) / (2n)!)."""
    total = 0.0
    for n in range(n_terminos + 1):
        total += ((-1) ** n) * (x ** (2 * n)) / math.factorial(2 * n)
    return total


def error_taylor_cos(x: float, n_terminos: int) -> float:
    """Error |cos(x) - Taylor(x, N)|, como Δ(x, N) del manual §5.1."""
    return abs(math.cos(x) - taylor_cos(x, n_terminos))


def derivada_fraccionaria_xp(x: float, alpha: float, p: float) -> float:
    """Derivada fraccionaria D^alpha de x^p, para x >= 0.

    Fórmula (la misma que dan las definiciones de la lámina
    'Fractional Derivative' de LiNeΔX — Riemann-Liouville / Caputo
    coinciden para potencias con condiciones iniciales cero):

        D^alpha x^p = Gamma(p+1) / Gamma(p+1-alpha) * x^(p-alpha)

    Verificaciones que se usan como control, estilo Fuenlabrada:
    con p = 2, alpha = 0 recupera x^2, alpha = 1 da 2x y alpha = 2 da 2.
    Para f(x) = x^2/2, multiplica el resultado por 1/2.
    Requiere 0 <= alpha < p + 1 y x >= 0.
    """
    if x < 0:
        raise ValueError("x debe ser >= 0")
    if not 0 <= alpha < p + 1:
        raise ValueError(f"alpha debe estar en [0, {p + 1}) para p = {p}")
    exponente = p - alpha
    if x == 0:
        if exponente > 0:
            return 0.0
        if exponente == 0:
            return float(math.gamma(p + 1) / math.gamma(p + 1 - alpha))
        raise ValueError("D^alpha x^p no está definida en x = 0 cuando p - alpha < 0")
    return float(math.gamma(p + 1) / math.gamma(p + 1 - alpha) * x**exponente)


def derivada_fraccionaria_seno(x: float, alpha: float, n_terminos: int = 25) -> float:
    """Derivada fraccionaria D^alpha de sin(x), por serie término a término.

    sin(x) = sum (-1)^n * x^(2n+1) / (2n+1)! y cada potencia se deriva
    con la fórmula de derivada_fraccionaria_xp, lo que simplifica a:

        D^alpha sin(x) = sum (-1)^n * x^(2n+1-alpha) / Gamma(2n+2-alpha)

    Es la curva D^alpha sin(x) que muestra la lámina de LiNeΔX.
    Verificaciones: alpha = 0 recupera sin(x) y alpha = 1 da cos(x).
    Requiere 0 <= alpha <= 2 y x >= 0.
    """
    if x < 0:
        raise ValueError("x debe ser >= 0")
    if not 0 <= alpha <= 2:
        raise ValueError("alpha debe estar en [0, 2] para sin(x)")
    total = 0.0
    for n in range(n_terminos):
        total += ((-1) ** n) * x ** (2 * n + 1 - alpha) / math.gamma(2 * n + 2 - alpha)
    return float(total)


def _r2(y_real: np.ndarray, y_ajustado: np.ndarray) -> float:
    ss_res = float(np.sum((y_real - y_ajustado) ** 2))
    ss_tot = float(np.sum((y_real - np.mean(y_real)) ** 2))
    if ss_tot == 0:
        return 1.0 if ss_res == 0 else 0.0
    return 1.0 - ss_res / ss_tot


def ajuste_lineal(xs, ys: np.ndarray) -> dict:
    """Ajuste y = a*x + b por mínimos cuadrados. Devuelve a, b, R² y pronóstico."""
    xs = np.asarray(xs, dtype=float)
    ys = np.asarray(ys, dtype=float)
    a, b = np.polyfit(xs, ys, 1)
    y_aj = a * xs + b
    return {
        "tipo": "lineal",
        "a": float(a),
        "b": float(b),
        "formula": f"y = {a:.4f}*x + {b:.4f}",
        "r2": _r2(ys, y_aj),
        "proyectar": lambda x_nuevo: float(a * x_nuevo + b),
    }


def ajuste_cuadratico(xs, ys: np.ndarray) -> dict:
    """Ajuste y = a*x² + b*x + c por mínimos cuadrados."""
    xs = np.asarray(xs, dtype=float)
    ys = np.asarray(ys, dtype=float)
    a, b, c = np.polyfit(xs, ys, 2)
    y_aj = a * xs**2 + b * xs + c
    return {
        "tipo": "cuadratico",
        "a": float(a),
        "b": float(b),
        "c": float(c),
        "formula": f"y = {a:.4f}*x^2 + {b:.4f}*x + {c:.4f}",
        "r2": _r2(ys, y_aj),
        "proyectar": lambda x_nuevo: float(a * x_nuevo**2 + b * x_nuevo + c),
    }


def mejor_ajuste(xs, ys: np.ndarray) -> dict:
    """Elige entre lineal y cuadrático por R². Si empatan, gana el lineal (más simple)."""
    lineal = ajuste_lineal(xs, ys)
    cuadratico = ajuste_cuadratico(xs, ys)
    return cuadratico if cuadratico["r2"] > lineal["r2"] + 1e-9 else lineal


def exportar_csv(ruta: str | Path, xs, ys, nombre_y: str = "f(x)") -> Path:
    """Tabla estándar: x, f(x)."""
    ruta = Path(ruta)
    ruta.parent.mkdir(parents=True, exist_ok=True)
    with ruta.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["x", nombre_y])
        for x, y in zip(xs, ys):
            w.writerow([f"{float(x):.6f}", f"{float(y):.6f}"])
    return ruta


def graficar_svg(
    ruta: str | Path,
    xs,
    series: list[tuple[str, np.ndarray]],
    titulo: str,
    proyeccion: tuple[str, np.ndarray, np.ndarray] | None = None,
    ancho: int = 900,
    alto: int = 520,
) -> Path:
    """Gráfica estándar en SVG: ejes, cuadrícula, leyenda y series con COLORES.

    series: lista de (nombre, ys). proyeccion: (nombre, xs_proy, ys_proy),
    se dibuja punteada en COLOR_PROYECCION.
    """
    xs = np.asarray(xs, dtype=float)
    ruta = Path(ruta)
    ruta.parent.mkdir(parents=True, exist_ok=True)

    todos_y = np.concatenate([np.asarray(y, dtype=float) for _, y in series])
    if proyeccion is not None:
        todos_y = np.concatenate([todos_y, np.asarray(proyeccion[2], dtype=float)])
    x_min, x_max = float(xs.min()), float(xs.max())
    if proyeccion is not None:
        x_max = max(x_max, float(np.max(proyeccion[1])))
    y_min, y_max = float(todos_y.min()), float(todos_y.max())
    if y_max == y_min:
        y_max, y_min = y_max + 1, y_min - 1
    pad_x = (x_max - x_min) * 0.03 or 1
    pad_y = (y_max - y_min) * 0.08 or 1
    x_min, x_max = x_min - pad_x, x_max + pad_x
    y_min, y_max = y_min - pad_y, y_max + pad_y

    ml, mr, mt, mb = 70, 20, 46, 54  # márgenes
    w, h = ancho - ml - mr, alto - mt - mb

    def px(x: float) -> float:
        return ml + (x - x_min) / (x_max - x_min) * w

    def py(y: float) -> float:
        return mt + (1 - (y - y_min) / (y_max - y_min)) * h

    partes: list[str] = []
    partes.append(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{ancho}" height="{alto}" '
        f'viewBox="0 0 {ancho} {alto}" font-family="Arial, sans-serif">'
    )
    partes.append('<rect width="100%" height="100%" fill="white"/>')
    partes.append(f'<text x="{ancho/2}" y="28" text-anchor="middle" font-size="18" font-weight="bold">{titulo}</text>')
    # Cuadrícula + etiquetas
    for i in range(6):
        gx = ml + w * i / 5
        xv = x_min + (x_max - x_min) * i / 5
        partes.append(f'<line x1="{gx:.1f}" y1="{mt}" x2="{gx:.1f}" y2="{mt+h}" stroke="#e5e7eb"/>')
        partes.append(f'<text x="{gx:.1f}" y="{mt+h+20}" text-anchor="middle" font-size="11" fill="#374151">{xv:.2f}</text>')
    for i in range(6):
        gy = mt + h * i / 5
        yv = y_max - (y_max - y_min) * i / 5
        partes.append(f'<line x1="{ml}" y1="{gy:.1f}" x2="{ml+w}" y2="{gy:.1f}" stroke="#e5e7eb"/>')
        partes.append(f'<text x="{ml-8}" y="{gy+4:.1f}" text-anchor="end" font-size="11" fill="#374151">{yv:.2f}</text>')
    # Ejes
    partes.append(f'<line x1="{ml}" y1="{mt+h}" x2="{ml+w}" y2="{mt+h}" stroke="#111827" stroke-width="1.5"/>')
    partes.append(f'<line x1="{ml}" y1="{mt}" x2="{ml}" y2="{mt+h}" stroke="#111827" stroke-width="1.5"/>')
    # Series
    for k, (nombre, ys) in enumerate(series):
        color = COLORES[k % len(COLORES)]
        pts = " ".join(f"{px(float(x)):.1f},{py(float(y)):.1f}" for x, y in zip(xs, ys))
        partes.append(f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="2.5"/>')
        partes.append(f'<rect x="{ml+10+k*170}" y="{alto-22}" width="14" height="14" fill="{color}"/>')
        partes.append(f'<text x="{ml+28+k*170}" y="{alto-11}" font-size="12">{nombre}</text>')
    if proyeccion is not None:
        nombre, xs_p, ys_p = proyeccion
        pts = " ".join(f"{px(float(x)):.1f},{py(float(y)):.1f}" for x, y in zip(xs_p, ys_p))
        partes.append(f'<polyline points="{pts}" fill="none" stroke="{COLOR_PROYECCION}" stroke-width="2.5" stroke-dasharray="7 5"/>')
    partes.append("</svg>")
    ruta.write_text("\n".join(partes), encoding="utf-8")
    return ruta
