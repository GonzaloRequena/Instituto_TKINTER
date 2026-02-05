import sqlite3
from config.settings import DB_PATH
from database.queries import INSERT_DIRECCION, SELECT_ALL_DIRECCION, DELETE_CARGO_DIRECCION


class DireccionModel:
    def asignar_cargo(self, persona_id, cargo):
        """Inserta un registro en la tabla miembros_direccion."""
        try:
            with sqlite3.connect(DB_PATH) as conn:
                cursor = conn.cursor()
                cursor.execute(INSERT_DIRECCION, (persona_id, cargo))
                conn.commit()
                return True, f"Cargo de {cargo} asignado correctamente."
        except sqlite3.Error as e:
            return False, f"Error al asignar cargo: {e}"

    def eliminar_cargo(self, persona_id):
        """Elimina a un profesor de la tabla de dirección sin borrarlo de la tabla profesores."""
        try:
            with sqlite3.connect(DB_PATH) as conn:
                cursor = conn.cursor()
                cursor.execute(DELETE_CARGO_DIRECCION, (persona_id,))
                conn.commit()
                return True, "Cargo revocado correctamente."
        except sqlite3.Error as e:
            return False, f"Error al revocar cargo: {e}"

    def obtener_equipo_directivo(self):
        """Retorna los datos de dirección uniendo personas y profesores."""
        try:
            with sqlite3.connect(DB_PATH) as conn:
                cursor = conn.cursor()
                cursor.execute(SELECT_ALL_DIRECCION)
                return cursor.fetchall()
        except sqlite3.Error:
            return []