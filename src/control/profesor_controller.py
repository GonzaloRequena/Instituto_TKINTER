import sqlite3
from config.settings import DB_PATH
from database.queries import DELETE_PERSONA_BY_DNI
from src.model import Profesor, ProfesorModel
from utils import validar_campos_vacios

class ProfesorController:

    def __init__(self):
        self.model = ProfesorModel()

    def registrar_profesor(self, dni, nombre, apellidos, departamento, email):
        # 1. Validar campos
        valido, msg = validar_campos_vacios(DNI=dni, Nombre=nombre, Dept=departamento)
        if not valido:
            return False, msg

        # 2. Crear instancia del objeto Profesor
        nuevo_profe = Profesor(dni, nombre, apellidos, departamento, email)

        # 3. Enviar al modelo
        return self.model.crear_profesor(nuevo_profe)

    def listar_profesores(self):
        return self.model.obtener_profesores()

    def modificar_profesor(self, dni, nombre, apellidos, email, departamento):
        if not dni or not nombre or not departamento:
            return False, "DNI, Nombre y Departamento son obligatorios."

        return self.model.actualizar_profesor(dni, nombre, apellidos, email, departamento)

    def eliminar_profesor(self, dni: str):
        """
        Elimina un profesor de la base de datos.
        Gracias al ON DELETE CASCADE, se borrarán automáticamente
        sus datos en las tablas 'alumnos' o 'profesores'.
        """
        try:
            with sqlite3.connect(DB_PATH) as conn:
                cursor = conn.cursor()

                # Forzamos la activación de claves foráneas en esta conexión
                cursor.execute("PRAGMA foreign_keys = ON;")

                cursor.execute(DELETE_PERSONA_BY_DNI, (dni,))
                conn.commit()

                if cursor.rowcount > 0:
                    return True, f"Profesor con DNI {dni} eliminado."
                else:
                    return False, "No se encontró el registro."

        except sqlite3.Error as e:
            return False, f"Error de base de datos: {e}"