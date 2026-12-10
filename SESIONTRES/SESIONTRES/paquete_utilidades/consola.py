import logging

import colorama

colorama.init(autoreset=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    filename="app.log",
)

COLORES = {
    "rojo": colorama.Fore.RED,
    "verde": colorama.Fore.GREEN,
    "amarillo": colorama.Fore.YELLOW,
    "azul": colorama.Fore.BLUE,
    "magenta": colorama.Fore.MAGENTA,
    "cyan": colorama.Fore.CYAN,
    "blanco": colorama.Fore.WHITE,
}


def imprimir_color(mensaje: str, color: str = "blanco") -> None:
    """Imprime el mensaje en el color indicado (blanco si no existe)."""
    print(COLORES.get(color, COLORES["blanco"]) + mensaje)


def log_info(mensaje: str) -> None:
    logging.info(mensaje)


def log_advertencia(mensaje: str) -> None:
    logging.warning(mensaje)
