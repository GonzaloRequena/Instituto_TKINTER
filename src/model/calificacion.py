class Calificacion:
    def __init__(self, alumno_id, clase_id, convocatoria, nota, id=None):
        self.__id = id
        self.__alumno_id = alumno_id
        self.__clase_id = clase_id
        self.__convocatoria = convocatoria
        self.__nota = self._validar_nota(nota)

    def _validar_nota(self, valor):
        # Requisito del enunciado: Controlar errores y rangos
        try:
            n = float(valor)
            if 0 <= n <= 10:
                return n
            raise ValueError("La nota debe estar entre 0 y 10")
        except ValueError:
            raise ValueError("Formato de nota no válido")

    @property
    def nota(self):
        return self.__nota

    @property
    def convocatoria(self):
        return self.__convocatoria

    @property
    def alumno_id(self):
        return self.__alumno_id

    @property
    def clase_id(self):
        return self.__clase_id