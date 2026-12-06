import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from fibonacci import fibonacci_iter, fibonacci_rec, fibonacci_sequence, MAX_N


def test_valores_conocidos():
    esperado = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144]
    for i, v in enumerate(esperado):
        assert fibonacci_iter(i) == v
        assert fibonacci_rec(i) == v


def test_serie_completa():
    assert fibonacci_sequence(12) == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144]


def test_limite_superior():
    try:
        fibonacci_iter(MAX_N)
        raise AssertionError("Debió lanzar ValueError")
    except ValueError:
        pass


def test_negativo():
    try:
        fibonacci_iter(-1)
        raise AssertionError("Debió lanzar ValueError")
    except ValueError:
        pass
