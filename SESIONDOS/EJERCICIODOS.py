#VALERIA CALDERÓN TEJEDA
#SESIÓN DOS
#EJERCICIO DOS

from datetime import datetime
from functools import wraps
import time


# Decorador personalizado para monitorear tareas del sistema
def monitorear_proceso(funcion):
    @wraps(funcion)
    def envoltura(*args, **kwargs):
        marca_inicio = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        tiempo_inicio = time.perf_counter()

        print(f"[{marca_inicio}] Ejecutando '{funcion.__name__}'...")

        resultado = funcion(*args, **kwargs)

        tiempo_fin = time.perf_counter()
        marca_fin = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        duracion = tiempo_fin - tiempo_inicio

        print(f"[{marca_fin}] Finalizado '{funcion.__name__}' en {duracion:.4f} segundos")

        return resultado

    return envoltura


@monitorear_proceso
def enviar_notificacion(destinatario: str, mensaje: str) -> str:
    time.sleep(1.5)
    return f"Correo enviado a {destinatario} con el texto: '{mensaje}'"


@monitorear_proceso
def calcular_promedio(calificaciones: list[float]) -> float:
    return sum(calificaciones) / len(calificaciones)


def main() -> None:
    estado_envio = enviar_notificacion("usuario@axity.com", "Bienvenido al curso")
    print(f"Resultado: {estado_envio}\n")

    promedio = calcular_promedio([9.5, 8.0, 10.0, 9.0])
    print(f"Promedio calculado: {promedio:.2f}")


if __name__ == "__main__":
    main()
