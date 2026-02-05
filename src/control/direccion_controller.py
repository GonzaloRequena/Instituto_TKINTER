from src.model import DireccionModel


class DireccionController:
    def __init__(self):
        self.model = DireccionModel()

    def asignar_cargo_direccion(self, dni, cargo):
        """Busca al profesor por DNI y le asigna el cargo especificado."""
        if not dni or not cargo:
            return False, "El DNI y el cargo son obligatorios."

        # Reutilizamos la lógica de buscar ID por DNI (puedes mover este método a un Utils o BaseController)
        persona_id = self._obtener_id_por_dni(dni)
        if not persona_id:
            return False, "No se encontró ningún profesor con ese DNI."

        return self.model.asignar_cargo(persona_id, cargo)

    def quitar_cargo_direccion(self, dni):
        """Revoca el cargo directivo asociado a un DNI."""
        persona_id = self._obtener_id_por_dni(dni)
        if not persona_id:
            return False, "DNI no encontrado."
        return self.model.eliminar_cargo(persona_id)

    def listar_direccion(self):
        return self.model.obtener_equipo_directivo()

    def _obtener_id_por_dni(self, dni):
        import sqlite3
        from config.settings import DB_PATH
        try:
            with sqlite3.connect(DB_PATH) as conn:
                res = conn.execute("SELECT id FROM personas WHERE dni = ?", (dni,)).fetchone()
                return res[0] if res else None
        except:
            return None