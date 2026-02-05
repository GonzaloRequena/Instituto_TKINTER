from src.model import Clase, ClaseModel

class ClaseController:
    def __init__(self):
        self.model = ClaseModel()

    def crear_nueva_clase(self, profesor_id, aula_id, asignatura_id, anio):
        # Aquí podrías añadir validaciones de conflicto (ej: aula ocupada el mismo año)
        if not all([profesor_id, aula_id, asignatura_id, anio]):
            return False, "Faltan datos para crear la clase"

        nueva_clase = Clase(profesor_id, aula_id, asignatura_id, anio)
        return self.model.crear_clase(nueva_clase)

    def obtener_resumen_clases(self):
        """Retorna la info legible (nombres en lugar de IDs) para la vista"""
        return self.model.obtener_info_completa_clases()