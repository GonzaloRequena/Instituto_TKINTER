import sqlite3
from config.settings import DB_PATH
from database.queries import INSERT_PERSONA, INSERT_PROFESOR, SELECT_ALL_PROFESORES, UPDATE_PROFESOR, \
    UPDATE_DEPARTAMENTO_PROFESOR


class ProfesorModel:
    def crear_profesor(self, profesor_obj):
        conn = sqlite3.connect(DB_PATH)
        try:
            cursor = conn.cursor()
            # Usamos los atributos de la clase padre Persona
            # Extraemos nombre y apellidos directamente de los atributos privados si es necesario,
            # pero lo ideal es pasarle los datos limpios.

            # Para evitar el error del split(), lo mejor es que Persona guarde nombre y apellidos por separado
            # o pasar los parámetros desglosados.
            cursor.execute(INSERT_PERSONA, (
                profesor_obj.dni,
                profesor_obj._Persona__nombre,  # Acceso a atributo privado (o crea un getter para nombre)
                profesor_obj._Persona__apellidos,
                profesor_obj.email,
                'profesor'
            ))
            persona_id = cursor.lastrowid

            # Insertamos en la tabla profesores
            cursor.execute(INSERT_PROFESOR, (persona_id, profesor_obj.departamento))
            conn.commit()
            return True, "Profesor registrado correctamente"
        except sqlite3.Error as e:
            conn.rollback()
            return False, f"Error al guardar: {e}"
        finally:
            conn.close()

    def obtener_profesores(self):
        """Retorna la lista de todos los profesores registrados"""
        try:
            with sqlite3.connect(DB_PATH) as conn:
                cursor = conn.cursor()
                cursor.execute(SELECT_ALL_PROFESORES)
                return cursor.fetchall()
        except sqlite3.Error as e:
            print(f"Error al obtener profesores: {e}")
            return []

    def actualizar_profesor(self, dni, nombre, apellidos, email, departamento):
        try:
            with sqlite3.connect(DB_PATH) as conn:
                cursor = conn.cursor()
                # 1. Actualizar tabla personas
                cursor.execute(UPDATE_PROFESOR, (nombre, apellidos, email, dni))
                # 2. Actualizar tabla profesores (departamento)
                cursor.execute(UPDATE_DEPARTAMENTO_PROFESOR, (departamento, dni))

                conn.commit()
                return cursor.rowcount > 0, "Profesor actualizado correctamente."
        except sqlite3.Error as e:
            return False, f"Error en BD: {e}"