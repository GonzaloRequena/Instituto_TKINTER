"""
Utilidades de validación para entradas de usuario
"""

def validar_contrasena(password: str):
    """Valida que la contraseña cumpla los requisitos mínimos"""
    valido = False
    if not password:
        mensaje = "La contraseña no puede estar vacía"
    elif len(password) < 4:
        mensaje = "La contraseña debe tener al menos 4 caracteres"
    else:
        valido = True
        mensaje = "Contraseña válida"
    return valido, mensaje

def validar_nota(nota_str: str):
    """Valida que la nota sea un número entre 0 y 10 (Requisito del enunciado)"""
    try:
        nota = float(nota_str)
        if 0 <= nota <= 10:
            return True, nota
        return False, "La nota debe estar entre 0 y 10"
    except ValueError:
        return False, "La nota debe ser un número válido"

def validar_campos_vacios(**campos):
    """
    Recibe campos como (nombre=valor) y verifica que no estén vacíos.
    Ejemplo: validar_campos_vacios(Nombre=self.entry_nombre.get())
    """
    for nombre, valor in campos.items():
        if not valor or str(valor).strip() == "":
            return False, f"El campo '{nombre}' es obligatorio"
    return True, "Campos correctos"