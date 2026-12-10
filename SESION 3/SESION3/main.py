from paquete_datos import api
from paquete_datos import archivos
from paquete_utilidades.consola import imprimir_color, log_info, log_advertencia
from paquete_utilidades.errores import PokemonError

URL_POKEMON = "https://pokeapi.co/api/v2/pokemon/25"  # Pikachu


def main() -> None:
    try:
        datos = api.obtener_datos(URL_POKEMON)

        imprimir_color("Datos obtenidos correctamente", "verde")
        imprimir_color(f"Pokémon: {datos['name']}", "amarillo")
        imprimir_color(f"Altura: {datos['height']}", "amarillo")
        imprimir_color(f"Peso: {datos['weight']}", "amarillo")

        archivos.guardar_json(datos, "data.json")

        cargados = archivos.cargar_json("data.json")
        if cargados:
            imprimir_color("Datos cargados desde el archivo JSON", "azul")
            url_habilidad = cargados["abilities"][0]["ability"]["url"]
            imprimir_color(f"URL de la primera habilidad: {url_habilidad}", "magenta")

        log_info("La ejecución fue exitosa")
        log_advertencia("Ejemplo de advertencia en el log")
    except PokemonError as e:
        imprimir_color(f"Error: {e}", "rojo")


if __name__ == "__main__":
    main()
