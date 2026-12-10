from typing import Protocol

from Sesion4.unitarias.src.calculadora import Calculadora


class CatalogoPrecios(Protocol):
    def obtener_precio(self, nombre: str) -> float: ...


class Cafeteria:
    """Calcula el total de una compra con descuento por volumen e IVA."""

    TASA_IVA = 0.16
    DESCUENTO_VOLUMEN = 0.10
    MINIMO_PARA_DESCUENTO = 5

    def __init__(self, catalogo: CatalogoPrecios, calculadora: Calculadora | None = None):
        self.catalogo = catalogo
        self.calc = calculadora or Calculadora()

    def calcular_total(self, nombre: str, unidades: int) -> float:
        if unidades < 1:
            raise ValueError("Se necesita al menos una unidad")

        bruto = self.calc.multiplicar(self.catalogo.obtener_precio(nombre), unidades)

        if unidades >= self.MINIMO_PARA_DESCUENTO:
            bruto = self.calc.restar(bruto, self.calc.multiplicar(bruto, self.DESCUENTO_VOLUMEN))

        return self.calc.multiplicar(bruto, 1 + self.TASA_IVA)
