import json


def guardar_json(datos: dict, nombre_archivo: str) -> None:
    try:
        with open(nombre_archivo, "w", encoding="utf-8") as archivo:
            json.dump(datos, archivo, indent=4)
        print(f"Datos guardados en {nombre_archivo}")
    except OSError as e:
        print(f"Error al guardar los datos: {e}")


def cargar_json(nombre_archivo: str) -> dict | None:
    try:
        with open(nombre_archivo, "r", encoding="utf-8") as archivo:
            return json.load(archivo)
    except FileNotFoundError:
        print(f"No existe el archivo: {nombre_archivo}")
    except json.JSONDecodeError:
        print(f"JSON inválido en {nombre_archivo}")
    except OSError as e:
        print(f"Error de E/S en {nombre_archivo}: {e}")
    return None
