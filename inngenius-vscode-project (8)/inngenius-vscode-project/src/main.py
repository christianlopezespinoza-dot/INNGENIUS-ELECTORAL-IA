"""Demo INNGENIUS — corre con: python src/main.py"""
from fibonacci import fibonacci_iter, fibonacci_sequence
from math_fuenlabrada import integral_definida_x2, antiderivada_potencia
from inngenius_agents import AGENTES, flujo_simple


def main() -> None:
    print("=== INNGENIUS — Panchito ===")
    print("De Chango a Inngenius")
    print()
    print("Fibonacci, N < 13:")
    for n in [7, 10, 12]:
        print(f"  fib({n}) = {fibonacci_iter(n)}")
    print(f"  Serie hasta 10: {fibonacci_sequence(10)}")
    print()
    print("Cálculo integral, Fuenlabrada:")
    print(f"  ∫ x^5 dx = {antiderivada_potencia(5)}")
    print(f"  ∫_0^2 x^2 dx = {integral_definida_x2(0, 2):.3f}")
    print()
    print("Agentes:")
    for a in AGENTES:
        print(f"  - {a.nombre}: {a.rol} — {a.tarea}")
    print()
    print("Flujo:")
    for paso in flujo_simple("Contenido 10x con IA"):
        print(f"  - {paso}")


if __name__ == "__main__":
    main()
