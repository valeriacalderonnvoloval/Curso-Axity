import requests

from paquete_utilidades.errores import PokemonError


def obtener_datos(url: str) -> dict:
    """Consulta la URL y regresa el JSON; lanza PokemonError si falla."""
    try:
        respuesta = requests.get(url, timeout=10)
        respuesta.raise_for_status()
        return respuesta.json()
    except requests.exceptions.RequestException as e:
        raise PokemonError(f"No se pudo obtener la URL {url}: {e}") from e
