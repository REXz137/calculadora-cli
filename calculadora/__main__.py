"""Punto de entrada de línea de comandos: ``python -m calculadora 2 + 3``."""

import sys

from .operaciones import sumar, restar, multiplicar, dividir

OPERADORES = {
    "+": sumar,
    "-": restar,
    "*": multiplicar,
    "/": dividir,
}


def main(argv: list[str]) -> int:
    if len(argv) != 3:
        print("Uso: python -m calculadora <a> <operador> <b>", file=sys.stderr)
        return 1

    a_texto, operador, b_texto = argv
    if operador not in OPERADORES:
        print(f"Operador no soportado: {operador}", file=sys.stderr)
        return 1

    a = float(a_texto)
    b = float(b_texto)
    resultado = OPERADORES[operador](a, b)

    # Mostrar como entero cuando el resultado no tiene parte decimal.
    if resultado == int(resultado):
        resultado = int(resultado)
    print(resultado)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
