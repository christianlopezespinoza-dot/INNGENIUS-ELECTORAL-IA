"""Diferenciales de orden superior, estilo Fuenlabrada.

Fuente: página escaneada que compartió Christian el 2026-12-02
(OCR revuelto, limpiada en el chat antes de programarla).

Idea general, con dx fijo (constante):
    dy   = f'(x)  dx
    d²y  = f''(x) dx²
    d³y  = f'''(x) dx³
    dⁿy  = f⁽ⁿ⁾(x) dxⁿ

La segunda diferencial es la diferencial de la primera, y la
tercera es la diferencial de la segunda. En el texto escaneado
venía `d²y = f'(x) d²x`, que es el error del OCR: va f''(x),
no f'(x).

Ejemplo del libro:
    y = 4x⁵ - 5x² - 1
    y'   = 20x⁴ - 10x        -> dy  = (20x⁴ - 10x) dx
    y''  = 80x³ - 10         -> d²y = (80x³ - 10) dx²
    y''' = 240x²             -> d³y = 240x² dx³

Un polinomio se guarda como lista de coeficientes en orden
ascendente: coefs[k] es el coeficiente de x^k. Así, el ejemplo
es [-1, 0, -5, 0, 0, 4].
"""
from __future__ import annotations

# y = 4x^5 - 5x^2 - 1, del ejemplo escaneado.
EJEMPLO_COEFS = [-1, 0, -5, 0, 0, 4]


def limpiar_coefs(coefs) -> list:
    """Quita los ceros de arriba, sin dejar la lista vacía."""
    coefs = list(coefs)
    if not coefs:
        raise ValueError("El polinomio necesita al menos un coeficiente")
    while len(coefs) > 1 and coefs[-1] == 0:
        coefs.pop()
    return coefs


def derivar_polinomio(coefs, orden: int = 1) -> list:
    """Deriva un polinomio `orden` veces. Orden 0 lo deja igual."""
    if orden < 0:
        raise ValueError("El orden de derivación no puede ser negativo")
    resultado = limpiar_coefs(coefs)
    for _ in range(orden):
        if len(resultado) == 1:
            return [0]
        resultado = [k * resultado[k] for k in range(1, len(resultado))]
        resultado = limpiar_coefs(resultado)
    return resultado


def evaluar_polinomio(coefs, x: float) -> float:
    """Evalúa el polinomio en x (método de Horner)."""
    total = 0.0
    for c in reversed(limpiar_coefs(coefs)):
        total = total * float(x) + float(c)
    return float(total)


def derivada_en(coefs, x: float, orden: int = 1) -> float:
    """f⁽ⁿ⁾(x): la derivada de orden n evaluada en x."""
    return evaluar_polinomio(derivar_polinomio(coefs, orden), x)


def diferencial(coefs, x: float, dx: float, orden: int = 1) -> float:
    """dⁿy = f⁽ⁿ⁾(x) · dxⁿ, con dx fijo. Orden 0 devuelve f(x)."""
    if orden < 0:
        raise ValueError("El orden de la diferencial no puede ser negativo")
    return float(derivada_en(coefs, x, orden) * (float(dx) ** orden))


def diferenciales_ejemplo(x: float, dx: float = 1.0) -> dict:
    """dy, d²y y d³y del ejemplo y = 4x⁵ - 5x² - 1 en (x, dx)."""
    return {
        "y": evaluar_polinomio(EJEMPLO_COEFS, x),
        "dy": diferencial(EJEMPLO_COEFS, x, dx, 1),
        "d2y": diferencial(EJEMPLO_COEFS, x, dx, 2),
        "d3y": diferencial(EJEMPLO_COEFS, x, dx, 3),
        "f_prima": derivada_en(EJEMPLO_COEFS, x, 1),
        "f_segunda": derivada_en(EJEMPLO_COEFS, x, 2),
        "f_tercera": derivada_en(EJEMPLO_COEFS, x, 3),
        "x": float(x),
        "dx": float(dx),
    }


def polinomio_a_texto(coefs) -> str:
    """Texto legible, p. ej. '4x^5 - 5x^2 - 1'."""
    coefs = limpiar_coefs(coefs)
    partes = []
    for k in range(len(coefs) - 1, -1, -1):
        c = coefs[k]
        if c == 0:
            continue
        abs_c = abs(c)
        if k == 0:
            termino = f"{abs_c:g}"
        elif k == 1:
            termino = "x" if abs_c == 1 else f"{abs_c:g}x"
        else:
            termino = f"x^{k}" if abs_c == 1 else f"{abs_c:g}x^{k}"
        if not partes:
            partes.append(("-" if c < 0 else "") + termino)
        else:
            partes.append((" - " if c < 0 else " + ") + termino)
    return "".join(partes) if partes else "0"
