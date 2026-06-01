from app.usuarios.validaciones import validar_nombre, validar_edad

usuarios = []


def registrar_usuario(nombre, edad):
    validar_nombre(nombre)
    validar_edad(edad)

    usuario = {
        "nombre": nombre,
        "edad": edad
    }

    usuarios.append(usuario)


def listar_usuarios():
    if not usuarios:
        print("\nNo hay usuarios registrados.")
        return

    print("\nUsuarios registrados:")

    for usuario in usuarios:
        print(f"Nombre: {usuario['nombre']} | Edad: {usuario['edad']}")


def buscar_usuario(nombre):
    for usuario in usuarios:
        if usuario["nombre"].lower() == nombre.lower():
            return usuario

    return None