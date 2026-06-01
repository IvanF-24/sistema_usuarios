from app.config.settings import (
    APP_NAME,
    APP_VERSION,
    ADMIN_USER
)

from app.usuarios.gestor import (
    registrar_usuario,
    listar_usuarios,
    buscar_usuario
)


def mostrar_menu():
    print("\n========================")
    print(APP_NAME)
    print(f"Versión {APP_VERSION}")
    print(f"Administrador: {ADMIN_USER}")
    print("========================")
    print("1. Registrar usuario")
    print("2. Listar usuarios")
    print("3. Buscar usuario")
    print("4. Salir")


while True:
    mostrar_menu()

    opcion = input("Seleccione una opción: ")

    if opcion == "1":

        try:
            nombre = input("Nombre: ")
            edad = int(input("Edad: "))

            registrar_usuario(nombre, edad)

            print("Usuario registrado correctamente.")

        except ValueError as error:
            print(f"Error: {error}")

    elif opcion == "2":
        listar_usuarios()

    elif opcion == "3":
        nombre = input("Ingrese el nombre a buscar: ")

        usuario = buscar_usuario(nombre)

        if usuario:
            print(
                f"Usuario encontrado -> "
                f"{usuario['nombre']} "
                f"({usuario['edad']} años)"
            )
        else:
            print("Usuario no encontrado.")

    elif opcion == "4":
        print("Hasta luego.")
        break

    else:
        print("Opción inválida.")