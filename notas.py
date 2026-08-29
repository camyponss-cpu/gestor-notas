import json
import os
from datetime import datetime

# Nombre del archivo donde se guardarán los datos
ARCHIVO_NOTAS = "notas.json"


def cargar_notas():
    """Lee el archivo JSON y devuelve la lista de notas.
    Si el archivo no existe o está vacío, devuelve una lista vacía.
    """
    if not os.path.exists(ARCHIVO_NOTAS):
        return []

    try:
        with open(ARCHIVO_NOTAS, "r", encoding="utf-8") as archivo:
            return json.load(archivo)
    except (json.JSONDecodeError, OSError):
        # Si ocurre un error al leer el archivo, evita que el programa falle
        print("\n⚠️ No se pudieron cargar las notas previas. Se iniciará desde cero.")
        return []


def guardar_notas(notas):
    """Guarda la lista completa de notas en el archivo JSON."""
    try:
        with open(ARCHIVO_NOTAS, "w", encoding="utf-8") as archivo:
            json.dump(notas, archivo, ensure_ascii=False, indent=4)
    except OSError:
        print("\n⚠️ Ocurrió un error al intentar guardar en el archivo.")


def agregar_nota(notas):
    """Pide los datos de la nota al usuario y la agrega a la lista."""
    print("\n--- AGREGAR NUEVA NOTA ---")

    # Validación básica: el título no puede estar en blanco
    titulo = input("Título de la nota: ").strip()
    while not titulo:
        print("El título es obligatorio.")
        titulo = input("Título de la nota: ").strip()

    contenido = input("Contenido: ").strip()

    categoria = input("Categoría (ej. Personal, Escuela, Trabajo): ").strip()
    if not categoria:
        categoria = "General"  # Valor por defecto si lo deja vacío

    # Genera la fecha y hora actual automáticamente
    fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Crea el diccionario de la nueva nota
    nueva_nota = {
        "id": len(notas) + 1,
        "titulo": titulo,
        "contenido": contenido,
        "categoria": categoria,
        "fecha_creacion": fecha,
    }

    notas.append(nueva_nota)
    guardar_notas(notas)
    print("✅ ¡Nota guardada con éxito!")


def listar_notas(notas):
    """Muestra todas las notas almacenadas en la pantalla."""
    print("\n--- LISTA DE NOTAS ---")

    if not notas:
        print("No hay notas guardadas.")
        return

    for nota in notas:
        print(f"\n[{nota['id']}] {nota['titulo'].upper()}")
        print(
            f"    Categoría: {nota['categoria']} | Fecha: {nota['fecha_creacion']}"
        )
        print(f"    Contenido: {nota['contenido']}")
        print("-" * 40)


def buscar_nota(notas):
    """Busca notas por palabras clave en título, contenido o categoría."""
    print("\n--- BUSCAR NOTA ---")

    if not notas:
        print("No hay notas disponibles para buscar.")
        return

    busqueda = (
        input("Ingresa el término de búsqueda o categoría: ").strip().lower()
    )
    resultados = []

    for nota in notas:
        if (
            busqueda in nota["titulo"].lower()
            or busqueda in nota["contenido"].lower()
            or busqueda in nota["categoria"].lower()
        ):
            resultados.append(nota)

    if resultados:
        print(f"\nSe encontraron {len(resultados)} nota(s):")
        listar_notas(resultados)
    else:
        print("❌ No se encontraron coincidencias.")


def editar_nota(notas):
    """Modifica una nota existente mediante su ID."""
    listar_notas(notas)
    if not notas:
        return

    try:
        id_buscado = int(
            input("\nIngresa el ID (número) de la nota que deseas editar: ")
        )
        nota_encontrada = None

        for nota in notas:
            if nota["id"] == id_buscado:
                nota_encontrada = nota
                break

        if nota_encontrada:
            print(
                f"\nEditando nota: '{nota_encontrada['titulo']}'"
            )
            print("(Deja en blanco y presiona Enter si no deseas cambiar ese campo)")

            nuevo_titulo = input(
                f"Nuevo título [{nota_encontrada['titulo']}]: "
            ).strip()
            nuevo_contenido = input(
                f"Nuevo contenido [{nota_encontrada['contenido']}]: "
            ).strip()
            nueva_categoria = input(
                f"Nueva categoría [{nota_encontrada['categoria']}]: "
            ).strip()

            if nuevo_titulo:
                nota_encontrada["titulo"] = nuevo_titulo
            if nuevo_contenido:
                nota_encontrada["contenido"] = nuevo_contenido
            if nueva_categoria:
                nota_encontrada["categoria"] = nueva_categoria

            guardar_notas(notas)
            print("✅ ¡Nota editada correctamente!")
        else:
            print("⚠️ No existe ninguna nota con ese ID.")

    except ValueError:
        print("⚠️ Error: Debes ingresar un número válido.")


def eliminar_nota(notas):
    """Elimina una nota seleccionada y actualiza los IDs de las demás."""
    listar_notas(notas)
    if not notas:
        return

    try:
        id_buscado = int(
            input("\nIngresa el ID (número) de la nota que deseas eliminar: ")
        )
        nota_a_eliminar = None

        for nota in notas:
            if nota["id"] == id_buscado:
                nota_a_eliminar = nota
                break

        if nota_a_eliminar:
            notas.remove(nota_a_eliminar)

            # Reorganizar los IDs para que sigan en orden (1, 2, 3...)
            for idx, nota in enumerate(notas, start=1):
                nota["id"] = idx

            guardar_notas(notas)
            print(
                f"✅ Se eliminó la nota '{nota_a_eliminar['titulo']}' con éxito."
            )
        else:
            print("⚠️ No existe ninguna nota con ese ID.")

    except ValueError:
        print("⚠️ Error: Debes ingresar un número válido.")


def menu_principal():
    """Controla la ejecución completa del programa."""
    notas = cargar_notas()

    while True:
        print("\n=================================")
        print("  GESTRIÓN DE NOTAS PERSONALES")
        print("=================================")
        print("1. Agregar nota")
        print("2. Listar notas")
        print("3. Buscar nota")
        print("4. Editar nota")
        print("5. Eliminar nota")
        print("6. Salir")

        opcion = input("Selecciona una opción (1-6): ").strip()

        if opcion == "1":
            agregar_nota(notas)
        elif opcion == "2":
            listar_notas(notas)
        elif opcion == "3":
            buscar_nota(notas)
        elif opcion == "4":
            editar_nota(notas)
        elif opcion == "5":
            eliminar_nota(notas)
        elif opcion == "6":
            print("\n¡Gracias por usar el sistema de notas!")
            break
        else:
            print("⚠️ Opción no válida. Ingresa un número del 1 al 6.")


# Punto de entrada principal
if __name__ == "__main__":
    menu_principal()