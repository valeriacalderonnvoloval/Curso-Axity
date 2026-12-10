from paquete_datos import api
from paquete_datos import archivos
from paquete_utilidades.consola import imprimir_color, log_info, log_advertencia
from paquete_utilidades.errores import ClimaError

# Clima actual de Teziutlán, Puebla (API pública Open-Meteo, sin clave)
LATITUD = 19.82
LONGITUD = -97.36
URL_CLIMA = (
    "https://api.open-meteo.com/v1/forecast"
    f"?latitude={LATITUD}&longitude={LONGITUD}"
    "&current_weather=true&timezone=America/Mexico_City"
)


def main() -> None:
    try:
        datos = api.obtener_datos(URL_CLIMA)
        actual = datos["current_weather"]

        imprimir_color("Datos obtenidos correctamente", "verde")
        imprimir_color(f"Temperatura: {actual['temperature']} °C", "amarillo")
        imprimir_color(f"Viento: {actual['windspeed']} km/h", "amarillo")
        imprimir_color(f"Hora de la medición: {actual['time']}", "amarillo")

        archivos.guardar_json(datos, "clima.json")

        cargados = archivos.cargar_json("clima.json")
        if cargados:
            imprimir_color("Datos cargados desde el archivo JSON", "azul")
            imprimir_color(f"Zona horaria: {cargados['timezone']}", "magenta")
            imprimir_color(f"Elevación: {cargados['elevation']} m", "cyan")

        log_info("La ejecución fue exitosa")
        log_advertencia("Ejemplo de advertencia en el log")
    except (ClimaError, KeyError) as e:
        imprimir_color(f"Error: {e}", "rojo")


if __name__ == "__main__":
    main()
