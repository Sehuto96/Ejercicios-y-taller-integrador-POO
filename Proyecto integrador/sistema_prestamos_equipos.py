# Sistema de Préstamos de Equipos
# Este programa permite gestionar equipos, préstamos y devoluciones.


# Diccionario principal donde se almacenan todos los equipos.
# Cada equipo tiene un estado de disponibilidad y una lista de préstamos.
equipos = {
    "Portátil HP": {
        "disponible": True,
        "prestamos": []
    },
    "Portátil Lenovo": {
        "disponible": True,
        "prestamos": []
    },
    "Computador Dell": {
        "disponible": True,
        "prestamos": []
    }
}


# Función para mostrar todos los equipos y su estado actual.
def mostrar_equipos():
    print("\n--- EQUIPOS REGISTRADOS ---")

    # Recorremos el diccionario para obtener el nombre y los datos de cada equipo.
    for nombre, datos in equipos.items():

        # Si disponible es True, mostramos "Disponible".
        if datos["disponible"]:
            estado = "Disponible"
        else:
            estado = "Prestado"

        print(f"- {nombre}: {estado}")


# Función para registrar un nuevo préstamo.
def registrar_prestamo():
    print("\n--- REGISTRAR PRÉSTAMO ---")

    # Primero mostramos los equipos para que el usuario pueda elegir uno.
    mostrar_equipos()

    nombre_equipo = input("\nIngrese el nombre exacto del equipo: ")

    # Verificamos si el equipo existe en el diccionario.
    if nombre_equipo not in equipos:
        print("El equipo no existe.")
        return

    # Verificamos si el equipo está disponible.
    if not equipos[nombre_equipo]["disponible"]:
        print("El equipo actualmente está prestado.")
        return

    # Solicitamos el nombre del usuario.
    usuario = input("Ingrese el nombre del usuario: ")

    # Solicitamos la fecha del préstamo.
    fecha = input("Ingrese la fecha del préstamo (DD/MM/AAAA): ")

    # Creamos una tupla con el usuario y la fecha.
    # Las tuplas no se pueden modificar después de crearlas.
    prestamo = (usuario, fecha)

    # Agregamos la tupla a la lista de préstamos del equipo.
    equipos[nombre_equipo]["prestamos"].append(prestamo)

    # Cambiamos el estado del equipo a no disponible.
    equipos[nombre_equipo]["disponible"] = False

    print("Préstamo registrado correctamente.")


# Función para devolver un equipo.
def devolver_equipo():
    print("\n--- DEVOLVER EQUIPO ---")

    nombre_equipo = input("Ingrese el nombre exacto del equipo: ")

    # Verificamos que el equipo exista.
    if nombre_equipo not in equipos:
        print("El equipo no existe.")
        return

    # Verificamos que el equipo esté actualmente prestado.
    if equipos[nombre_equipo]["disponible"]:
        print("El equipo ya está disponible.")
        return

    # Cambiamos el estado del equipo a disponible.
    equipos[nombre_equipo]["disponible"] = True

    print("Equipo devuelto correctamente.")


# Función para mostrar el historial de préstamos.
def ver_historial():
    print("\n--- HISTORIAL DE PRÉSTAMOS ---")

    # Recorremos todos los equipos registrados.
    for nombre, datos in equipos.items():
        print(f"\nEquipo: {nombre}")

        # Obtenemos la lista de préstamos del equipo.
        prestamos = datos["prestamos"]

        # Verificamos si la lista está vacía.
        if len(prestamos) == 0:
            print("Sin préstamos registrados.")
        else:
            # Recorremos cada tupla almacenada en la lista.
            for usuario, fecha in prestamos:
                print(f"- Usuario: {usuario} | Fecha: {fecha}")


# Función para agregar un nuevo equipo al sistema.
def agregar_equipo():
    print("\n--- AGREGAR EQUIPO ---")

    nombre_equipo = input("Ingrese el nombre del nuevo equipo: ")

    # Verificamos si el nombre ya existe en el diccionario.
    if nombre_equipo in equipos:
        print("El equipo ya existe en el sistema.")
        return

    # Agregamos el nuevo equipo con estado disponible
    # y una lista vacía para guardar futuros préstamos.
    equipos[nombre_equipo] = {
        "disponible": True,
        "prestamos": []
    }

    print("Equipo agregado correctamente.")


# Función principal que controla el menú del programa.
def menu():

    # El ciclo while permite que el menú aparezca repetidamente.
    while True:
        print("\n==============================")
        print("   SISTEMA DE PRÉSTAMOS")
        print("==============================")
        print("1. Ver equipos")
        print("2. Registrar préstamo")
        print("3. Devolver equipo")
        print("4. Ver historial de préstamos")
        print("5. Agregar nuevo equipo")
        print("6. Salir")

        opcion = input("\nSeleccione una opción: ")

        # Dependiendo de la opción, llamamos a una función diferente.
        if opcion == "1":
            mostrar_equipos()

        elif opcion == "2":
            registrar_prestamo()

        elif opcion == "3":
            devolver_equipo()

        elif opcion == "4":
            ver_historial()

        elif opcion == "5":
            agregar_equipo()

        elif opcion == "6":
            print("Gracias por utilizar el sistema.")
            break

        else:
            print("Opción no válida. Intente nuevamente.")


# Esta condición hace que el menú se ejecute cuando
# ejecutamos directamente este archivo.
if __name__ == "__main__":
    menu()
