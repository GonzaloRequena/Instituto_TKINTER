import sqlite3

from config.settings import DB_PATH
from database.queries import DELETE_PERSONA_BY_DNI
from src.model import AlumnoModel, Alumno
from utils import validar_campos_vacios


class AlumnoController:
    def __init__(self):
        self.model = AlumnoModel()

    def registrar_alumno(self, dni, nombre, apellidos, expediente, email, anio_academico="2025-2026"):
        # 1. Validar campos
        valido, msg = validar_campos_vacios(DNI=dni, Nombre=nombre, Expediente=expediente)
        if not valido:
            return False, msg

        # 2. Crear instancia del objeto Alumno
        nuevo_alumno = Alumno(dni, nombre, apellidos, expediente, email)

        # 3. Enviar al modelo
        exito, resultado = self.model.crear_alumno(nuevo_alumno)

        if exito:
            # Obtenemos el ID de la persona recién creada para matricularla
            # Necesitaremos que el modelo nos devuelva el ID o buscarlo por DNI
            alumno_id = self._obtener_id_alumno_por_dni(dni)
            if alumno_id:
                # Usamos el año pasado por parámetro
                self.model.matricular_alumno(alumno_id, anio_academico)

        return exito, resultado

    def _obtener_id_alumno_por_dni(self, dni):
        """Método auxiliar para recuperar el ID interno de la BD"""
        try:
            with sqlite3.connect(DB_PATH) as conn:
                res = conn.execute("SELECT id FROM personas WHERE dni = ?", (dni,)).fetchone()
                return res[0] if res else None
        except:
            return None

    def listar_alumnos(self):
        return self.model.obtener_alumnos()

    def eliminar_alumno(self, dni: str):
        """
        Elimina una persona de la base de datos.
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
                    return True, f"Registro con DNI {dni} eliminado correctamente."
                else:
                    return False, "No se encontró ningún registro con ese DNI."

        except sqlite3.Error as e:
            return False, f"Error de base de datos: {e}"

    def modificar_alumno(self, dni, nombre, apellidos, email):
        # Validamos que los campos básicos no vengan vacíos
        if not dni or not nombre:
            return False, "El DNI y el Nombre son obligatorios para identificar al alumno."

        return self.model.actualizar_alumno(dni, nombre, apellidos, email)