"""Pruebas de las operaciones aritméticas."""

import pytest

from calculadora.operaciones import sumar, restar, multiplicar, dividir


def test_sumar():
    assert sumar(2, 3) == 5


def test_restar():
    assert restar(5, 3) == 2


def test_multiplicar():
    assert multiplicar(4, 3) == 12


# Nota: falta una prueba para dividir(). Tu primer PR podría agregarla.
