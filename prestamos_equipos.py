# =========================================
# SISTEMA DE PRÉSTAMOS DE EQUIPOS
# =========================================

# Diccionario principal del sistema
equipos = {
    "Laptop Lenovo": {
        "disponible": True,
        "prestamos": []
    },

    "Monitor Samsung": {
        "disponible": True,
        "prestamos": []
    },

    "Proyector Epson": {
        "disponible": True,
        "prestamos": []
    }
}


# =========================================
# FUNCIÓN PARA MOSTRAR EQUIPOS
# =========================================
def mostrar_equipos():

    print("\n===== LISTA DE EQUIPOS =====")

    for nombre, datos in equipos.items():

        estado = "Disponible"

        if not datos["disponible"]:
            estado = "Prestado"

        print(f"- {nombre} | Estado: {estado}")


# =========================================
# FUNCIÓN PARA REGISTRAR PRÉSTAMOS
# =========================================
def registrar_prestamo():

    mostrar_equipos()

    nombre_equipo = input("\nIngrese el nombre exacto del equipo: ")

    # Validar existencia
    if nombre_equipo not in equipos:
        print("El equipo no existe.")
        return

    # Validar disponibilidad
    if not equipos[nombre_equipo]["disponible"]:
        print("El equipo ya está prestado.")
        return

    usuario = input("Ingrese el nombre del usuario: ")
    fecha = input("Ingrese la fecha del préstamo: ")

    # Crear tupla del préstamo
    prestamo = (usuario, fecha)

    # Guardar préstamo
    equipos[nombre_equipo]["prestamos"].append(prestamo)

    # Cambiar estado
    equipos[nombre_equipo]["disponible"] = False

    print("Préstamo registrado correctamente.")


# =========================================
# FUNCIÓN PARA DEVOLVER EQUIPOS
# =========================================
def devolver_equipo():

    nombre_equipo = input("\nIngrese el nombre exacto del equipo a devolver: ")

    # Validar existencia
    if nombre_equipo not in equipos:
        print("El equipo no existe.")
        return

    # Validar si está prestado
    if equipos[nombre_equipo]["disponible"]:
        print("El equipo ya está disponible.")
        return

    # Cambiar estado
    equipos[nombre_equipo]["disponible"] = True

    print("Equipo devuelto correctamente.")


# =========================================
# FUNCIÓN PARA VER HISTORIAL
# =========================================
def ver_historial():

    print("\n===== HISTORIAL DE PRÉSTAMOS =====")

    for nombre, datos in equipos.items():

        print(f"\nEquipo: {nombre}")

        prestamos = datos["prestamos"]

        if len(prestamos) == 0:
            print("Sin préstamos registrados.")

        else:

            for usuario, fecha in prestamos:
                print(f"Usuario: {usuario} | Fecha: {fecha}")


# =========================================
# FUNCIÓN PARA AGREGAR EQUIPOS
# =========================================
def agregar_equipo():

    nuevo_equipo = input("\nIngrese el nombre del nuevo equipo: ")

    # Validar si ya existe
    if nuevo_equipo in equipos:
        print("El equipo ya existe.")
        return

    # Agregar equipo
    equipos[nuevo_equipo] = {
        "disponible": True,
        "prestamos": []
    }

    print("Equipo agregado correctamente.")


# =========================================
# MENÚ PRINCIPAL
# =========================================
def menu():

    opcion = ""

    while opcion != "6":

        print("\n=================================")
        print(" SISTEMA DE PRÉSTAMOS DE EQUIPOS ")
        print("=================================")
        print("1. Ver equipos disponibles")
        print("2. Registrar préstamo")
        print("3. Devolver equipo")
        print("4. Ver historial de préstamos")
        print("5. Agregar nuevo equipo")
        print("6. Salir")

        opcion = input("Seleccione una opción: ")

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
            print("Saliendo del sistema...")

        else:
            print("Opción inválida.")


# =========================================
# EJECUCIÓN DEL PROGRAMA
# =========================================
menu()