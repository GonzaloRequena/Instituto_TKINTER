class Persona:
    def __init__(self, dni: str, nombre: str, apellidos: str, email: str = None):
        # Atributos privados (Visibilidad)
        self.__dni = dni
        self.__nombre = nombre
        self.__apellidos = apellidos
        self.__email = email

    # --- Propiedades (Getters) ---
    @property
    def dni(self):
        return self.__dni

    @property
    def nombre(self):
        return self.__nombre

    @property
    def apellidos(self):
        return self.__apellidos

    @property
    def email(self):
        return self.__email

    # --- Setters (Validaciones) ---
    @email.setter
    def email(self, valor: str):
        if "@" in valor:
            self.__email = valor
        else:
            raise ValueError("Email no válido")