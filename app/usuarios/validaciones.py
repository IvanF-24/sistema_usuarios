def validar_nombre(nombre):
    if not nombre.strip():
        raise ValueError("El nombre no puede estar vacío")
    return True


def validar_edad(edad):
    if edad < 0:
        raise ValueError("La edad no puede ser negativa")
    return True
