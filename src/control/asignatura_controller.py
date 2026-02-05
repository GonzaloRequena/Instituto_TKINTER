from src.model import Asignatura, AsignaturaModel

class AsignaturaController:
    def __init__(self):
        self.model = AsignaturaModel()

    def registrar_asignatura(self, nombre, departamento):
        if not nombre or not departamento:
            return False, "Todos los campos son obligatorios"

        nueva_asig = Asignatura(nombre, departamento)
        return self.model.crear_asignatura(nueva_asig)

    def listar_asignaturas(self):
        return self.model.obtener_asignaturas()