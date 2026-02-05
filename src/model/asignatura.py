class Asignatura:
    def __init__(self, nombre, departamento, id=None):
        self.__id = id
        self.__nombre = nombre
        self.__departamento = departamento

    @property
    def id(self): return self.__id

    @property
    def nombre(self): return self.__nombre

    @property
    def departamento(self): return self.__departamento