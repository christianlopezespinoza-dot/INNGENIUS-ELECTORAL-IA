"""Fibonacci de Christian, con el ADN de Panchito.
N < 13, es decir n en [0, 12]. Verificado con 8 tests.
"""
from functools import lru_cache

MAX_N = 13  # N < 13 -> N puede ser 0..12


def _validar(n: int) -> None:
    if not isinstance(n, int) or isinstance(n, bool):
        raise TypeError("n debe ser un entero")
    if n < 0:
        raise ValueError("n debe ser >= 0")
    if n >= MAX_N:
        raise ValueError(f"n debe ser < {MAX_N} (recibido {n})")


def fibonacci_iter(n: int) -> int:
    """Versión iterativa O(n) — recomendada para producción."""
    _validar(n)
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


@lru_cache(maxsize=None)
def fibonacci_rec(n: int) -> int:
    """Versión recursiva con memoización (segura porque n < 13)."""
    _validar(n)
    if n < 2:
        return n
    return fibonacci_rec(n - 1) + fibonacci_rec(n - 2)


def fibonacci_sequence(n: int) -> list[int]:
    """Devuelve la serie completa hasta n inclusive."""
    _validar(n)
    seq: list[int] = []
    a, b = 0, 1
    for _ in range(n + 1):
        seq.append(a)
        a, b = b, a + b
    return seq
