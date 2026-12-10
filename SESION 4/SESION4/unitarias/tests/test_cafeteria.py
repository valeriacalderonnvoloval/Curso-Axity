from unittest.mock import Mock

import pytest

from Sesion4.unitarias.src.cafeteria import Cafeteria
from Sesion4.unitarias.src.calculadora import Calculadora


class CatalogoFalso:
    def obtener_precio(self, nombre: str) -> float:
        return {"cafe": 40.0, "pan": 25.0}[nombre]


@pytest.fixture
def cafeteria():
    return Cafeteria(CatalogoFalso())


def test_total_sin_descuento(cafeteria):
    # 2 * 40 = 80, más 16% de IVA
    assert cafeteria.calcular_total("cafe", 2) == pytest.approx(92.8)


def test_total_con_descuento_por_volumen(cafeteria):
    # 5 * 25 = 125, -10% = 112.5, más 16% de IVA
    assert cafeteria.calcular_total("pan", 5) == pytest.approx(130.5)


@pytest.mark.parametrize("unidades", [0, -3])
def test_unidades_invalidas(cafeteria, unidades):
    with pytest.raises(ValueError, match="al menos una"):
        cafeteria.calcular_total("cafe", unidades)


def test_producto_inexistente(cafeteria):
    with pytest.raises(KeyError):
        cafeteria.calcular_total("jugo", 1)


def test_usa_la_calculadora_inyectada():
    calc = Mock(spec=Calculadora)
    calc.multiplicar.side_effect = [80.0, 92.8]

    cafeteria = Cafeteria(CatalogoFalso(), calculadora=calc)
    total = cafeteria.calcular_total("cafe", 2)

    assert calc.multiplicar.call_count == 2
    calc.restar.assert_not_called()
    assert total == 92.8
