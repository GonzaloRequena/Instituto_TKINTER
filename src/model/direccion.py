from .profesor import Profesor

class MiembroDireccion(Profesor):
    def __init__(self, dni, nombre, apellidos, departamento, cargo, email=None):
        # Hereda todo lo de profesor
        super().__init__(dni, nombre, apellidos, departamento, email)
        # Y añade su cargo específico (Director, Secretario...)
        self.__cargo = cargo

    @property
    def cargo(self):
        return self.__cargo