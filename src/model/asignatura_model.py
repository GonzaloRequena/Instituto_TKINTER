import sqlite3
from config.settings import DB_PATH
from database.queries import INSERT_ASIGNATURA, SELECT_ALL_ASIGNATURAS

class AsignaturaModel:
    def crear_asignatura(self, asignatura_obj):
        """Guarda una asignatura usando la query de queries.py"""
        try:
            with sqlite3.connect(DB_PATH) as conn:
                cursor = conn.cursor()
                cursor.execute(INSERT_ASIGNATURA, (
                    asignatura_obj.nombre,
                    asignatura_obj.departamento
                ))
                conn.commit()
                return True, "Asignatura registrada correctamente"
        except sqlite3.Error as e:
            return False, f"Error al guardar asignatura: {e}"

    def obtener_asignaturas(self):
        """Retorna todas las asignaturas"""
        try:
            with sqlite3.connect(DB_PATH) as conn:
                return conn.execute(SELECT_ALL_ASIGNATURAS).fetchall()
        except sqlite3.Error:
            return []