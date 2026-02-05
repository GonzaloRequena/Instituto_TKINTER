import sqlite3
from config.settings import DB_PATH
from database.queries import INSERT_CLASE, SELECT_INFO_CLASES

class ClaseModel:
    def crear_clase(self, clase_obj):
        try:
            with sqlite3.connect(DB_PATH) as conn:
                cursor = conn.cursor()
                cursor.execute(INSERT_CLASE, (
                    clase_obj.profesor_id,
                    clase_obj.aula_id,
                    clase_obj.asignatura_id,
                    clase_obj.anio_academico
                ))
                conn.commit()
                return True, "Clase programada con éxito"
        except sqlite3.Error as e:
            return False, str(e)

    def obtener_clases(self):
        try:
            with sqlite3.connect(DB_PATH) as conn:
                return conn.execute(SELECT_INFO_CLASES).fetchall()
        except sqlite3.Error:
            return []