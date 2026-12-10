class Calculadora:
    """Operaciones básicas con validaciones."""

    def sumar(self, x: float, y: float) -> float:
        return x + y

    def restar(self, x: float, y: float) -> float:
        return x - y

    def multiplicar(self, x: float, y: float) -> float:
        return x * y

    def dividir(self, dividendo: float, divisor: float) -> float:
        if divisor == 0:
            raise ZeroDivisionError("El divisor no puede ser cero")
        return dividendo / divisor

    def potencia(self, base: float, exponente: int) -> float:
        return base ** exponente

    def promedio(self, numeros: list[float]) -> float:
        if not numeros:
            raise ValueError("La lista no puede estar vacía")
        return self.dividir(sum(numeros), len(numeros))
