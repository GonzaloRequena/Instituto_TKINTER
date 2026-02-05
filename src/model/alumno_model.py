import sqlite3
from config.settings import DB_PATH
from database.queries import INSERT_PERSONA, INSERT_ALUMNO, SELECT_ALL_ALUMNOS, INSERT_MATRICULA, UPDATE_ALUMNO


class AlumnoModel:
    def crear_alumno(self, alumno_obj):
        """Recibe un objeto Alumno y lo guarda en la BD"""
        conn = sqlite3.connect(DB_PATH)
        try:
            cursor = conn.cursor()
            # 1. Insertar en la tabla base 'personas'
            cursor.execute(INSERT_PERSONA, (
                alumno_obj.dni,
                alumno_obj.nombre,
                alumno_obj.apellidos,
                alumno_obj.email,
                'alumno'
            ))

            persona_id = cursor.lastrowid  # Obtenemos el ID generado

            # 2. Insertar en la tabla específica 'alumnos'
            cursor.execute(INSERT_ALUMNO, (persona_id, alumno_obj.num_expediente))

            conn.commit()
            return True, "Alumno registrado correctamente"
        except sqlite3.Error as e:
            conn.rollback()
            return False, f"Error al guardar: {e}"
        finally:
            conn.close()

    def obtener_alumnos(self):
        """Retorna la lista de todos los alumnos registrados"""
        try:
            with sqlite3.connect(DB_PATH) as conn:
                cursor = conn.cursor()
                cursor.execute(SELECT_ALL_ALUMNOS)
                return cursor.fetchall()
        except sqlite3.Error as e:
            print(f"Error al obtener alumnos: {e}")
            return []

    def actualizar_alumno(self, dni, nombre, apellidos, email):
        try:
            with sqlite3.connect(DB_PATH) as conn:
                cursor = conn.cursor()
                cursor.execute(UPDATE_ALUMNO, (nombre, apellidos, email, dni))
                conn.commit()
                return cursor.rowcount > 0, "Datos del alumno actualizados."
        except sqlite3.Error as e:
            return False, f"Error al actualizar: {e}"

    def matricular_alumno(self, alumno_id, anio_academico):
        try:
            with sqlite3.connect(DB_PATH) as conn:
                cursor = conn.cursor()
                cursor.execute(INSERT_MATRICULA, (alumno_id, anio_academico))
                conn.commit()
                return True, "Matrícula realizada"
        except sqlite3.Error as e:
            return False, f"Error al matricular: {e}"