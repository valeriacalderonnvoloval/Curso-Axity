import pytest

from Sesion4.unitarias.src.calculadora import Calculadora


@pytest.fixture
def calc():
    return Calculadora()


@pytest.mark.parametrize(
    "x, y, esperado",
    [(2, 3, 5), (-1, 1, 0), (0.5, 0.25, 0.75)],
)
def test_sumar(calc, x, y, esperado):
    assert calc.sumar(x, y) == esperado


def test_restar(calc):
    assert calc.restar(9, 4) == 5
    assert calc.restar(1, 6) == -5


def test_multiplicar(calc):
    assert calc.multiplicar(6, 7) == 42
    assert calc.multiplicar(-3, 2) == -6


def test_dividir(calc):
    assert calc.dividir(9, 3) == 3
    assert calc.dividir(1, 4) == 0.25


def test_dividir_entre_cero_lanza_error(calc):
    with pytest.raises(ZeroDivisionError):
        calc.dividir(5, 0)


def test_potencia(calc):
    assert calc.potencia(2, 10) == 1024
    assert calc.potencia(5, 0) == 1


def test_promedio(calc):
    assert calc.promedio([8, 9, 10]) == 9


def test_promedio_lista_vacia(calc):
    with pytest.raises(ValueError, match="vacía"):
        calc.promedio([])
