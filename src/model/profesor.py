from .persona import Persona

class Profesor(Persona):
    def __init__(self, dni, nombre, apellidos, departamento, email=None):
        super().__init__(dni, nombre, apellidos, email)
        self.__departamento = departamento

    @property
    def departamento(self):
        return self.__departamento

    @departamento.setter
    def departamento(self, valor):
        if len(valor) > 2:
            self.__departamento = valor
        else:
            raise ValueError("El departamento debe tener un nombre válido.")