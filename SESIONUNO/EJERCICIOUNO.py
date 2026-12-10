#Valeria Calderón Tejeda
#SESIÓN UNO EJERCICIO UNO
#Crear una lista de cursos
cursos = [
    {
        "titulo": "Python desde cero",
        "costo": 500,
        "inscripciones_abiertas": True
    },
    {
        "titulo": "Bases de datos SQL",
        "costo": 450,
        "inscripciones_abiertas": False
    },
    {
        "titulo": "Desarrollo Web",
        "costo": 600,
        "inscripciones_abiertas": True
    }
]

# Imprimir los cursos con inscripciones abiertas
print("Cursos disponibles para inscripción:")

for curso in cursos:
    if curso["inscripciones_abiertas"]:
        print(f'{curso["titulo"]} - ${curso["costo"]}')

# Calcular el costo
alumnos = 3
ultimo_curso = cursos[2]
costo_total = ultimo_curso["costo"] * alumnos

print("\nCosto por grupo:")
print(f'Curso: {ultimo_curso["titulo"]}')
print(f'Alumnos: {alumnos}')
print(f'Total a pagar: ${costo_total}')
