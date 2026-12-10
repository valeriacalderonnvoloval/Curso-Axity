#VALERIA CALDERÓN TEJEDA
#FUNCIONES 
#CLASE 2
# Funcion para calcular el monto del descuento
def calcular_descuento(precio: float, descuento: float) -> float:
    return precio * descuento


# Funcion para calcular el precio con descuento aplicado
def calcular_precio_con_descuento(precio: float, descuento: float) -> float:
    monto_descuento = calcular_descuento(precio, descuento)
    return precio - monto_descuento


# Funcion para mostrar el resumen de la promocion
def mostrar_promocion(articulo: str, precio: float, descuento: float) -> None:
    monto_descuento = calcular_descuento(precio, descuento)
    precio_final = calcular_precio_con_descuento(precio, descuento)

    print("===== RESUMEN DE PROMOCION =====")
    print(f"Articulo: {articulo}")
    print(f"Precio original: ${precio:.2f}")
    print(f"Porcentaje descuento: {descuento * 100:.0f}%")
    print(f"Ahorro total: ${monto_descuento:.2f}")
    print(f"Total a pagar: ${precio_final:.2f}")


# Funcion principal
def main() -> None:
    articulo: str = "Laptop Gamer"
    precio: float = 18500.00
    descuento: float = 0.20

    mostrar_promocion(articulo, precio, descuento)


# Punto de entrada del programa
if __name__ == "__main__":
    main()
