import sqlite3
from config.settings import DB_PATH
from database.queries import *

class AulaController:
    def registrar_aula(self, nombre, capacidad):
        try:
            with sqlite3.connect(DB_PATH) as conn:
                conn.execute(INSERT_AULA, (nombre, capacidad))
                return True, "Aula creada correctamente"
        except Exception as e:
            return False, str(e)

    def listar_aulas(self):
        with sqlite3.connect(DB_PATH) as conn:
            return conn.execute(SELECT_AULAS).fetchall()

    def obtener_materiales_aula(self, aula_id):
        """Consulta en la BD los materiales asociados a un aula específica"""
        try:
            with sqlite3.connect(DB_PATH) as conn:
                # Usamos la constante que ya definiste en queries.py
                from database.queries import SELECT_MATERIALES_BY_AULA
                return conn.execute(SELECT_MATERIALES_BY_AULA, (aula_id,)).fetchall()
        except Exception as e:
            print(f"Error al obtener materiales: {e}")
            return []

    def añadir_material_a_aula(self, aula_id, nombre_mat, estado):
        try:
            with sqlite3.connect(DB_PATH) as conn:
                conn.execute(INSERT_MATERIAL, (aula_id, nombre_mat, estado))
                return True, "Material asignado"
        except Exception as e:
            return False, str(e)

    def eliminar_material(self, material_id):
        try:
            with sqlite3.connect(DB_PATH) as conn:
                cursor = conn.cursor()
                cursor.execute(DELETE_MATERIAL, (material_id,))
                conn.commit()
                if cursor.rowcount > 0:
                    return True, "Material eliminado correctamente."
                return False, "No se encontró el material."
        except Exception as e:
            return False, f"Error: {e}"