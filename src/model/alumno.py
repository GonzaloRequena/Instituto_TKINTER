from src.model import Persona

class Alumno(Persona):
    def __init__(self, dni, nombre, apellidos, num_expediente, email=None):
        # Llamada al constructor del padre
        super().__init__(dni, nombre, apellidos, email)
        self.__num_expediente = num_expediente

    @property
    def num_expediente(self):
        return self.__num_expediente