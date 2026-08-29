#Camila Rodriguez Ponce 

print("¡Bienvenido al Sistema de Registro de Estudiantes!")

total_estudiantes = int(input("¿Cuántos estudiantes vas registrar?: "))

lista_estudiantes = []

for i in range(total_estudiantes):
    print(f"\nDatos del estudiante #{i + 1}")
    nombre = input("Nombre: ")
    edad = int(input("Edad: "))
    carrera = input("Carrera: ")

    estudiante = {
        "Nombre": nombre,
        "Edad": edad,
        "Carrera": carrera
    }

    lista_estudiantes.append(estudiante)

print("¡Registro completado con éxito!")

print("Lista de estudiantes registrados:")
for est in lista_estudiantes:
    print(f"-> {estudiante}")