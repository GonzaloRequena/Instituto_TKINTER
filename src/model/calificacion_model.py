import sqlite3
from config.settings import DB_PATH
from database.queries import INSERT_CALIFICACION, SELECT_CALIFICACIONES_ALUMNO, DELETE_CALIFICACION, \
    SELECT_CLASES_POR_MATRICULA_ALUMNO


class CalificacionModel:
    def registrar_nota(self, calificacion_obj):
        """Guarda un objeto Calificacion en la BD"""
        try:
            with sqlite3.connect(DB_PATH) as conn:
                cursor = conn.cursor()
                cursor.execute(INSERT_CALIFICACION, (
                    calificacion_obj.alumno_id,
                    calificacion_obj.clase_id,
                    calificacion_obj.convocatoria,
                    calificacion_obj.nota
                ))
                conn.commit()
                return True, "Calificación registrada con éxito"
        except sqlite3.Error as e:
            return False, f"Error en BD: {e}"

    def obtener_notas_alumno(self, alumno_id):
        """Retorna las notas de un alumno para el DataGrid"""
        try:
            with sqlite3.connect(DB_PATH) as conn:
                # Retorna: (Asignatura, Año, Convocatoria, Nota)
                return conn.execute(SELECT_CALIFICACIONES_ALUMNO, (alumno_id,)).fetchall()
        except sqlite3.Error:
            return []

    def eliminar_nota(self, nota_id):
        try:
            with sqlite3.connect(DB_PATH) as conn:
                cursor = conn.cursor()
                cursor.execute(DELETE_CALIFICACION, (nota_id,))
                conn.commit()
                return cursor.rowcount > 0
        except sqlite3.Error:
            return False

    def listar_clases_aptas_alumno(self, alumno_id):
        """Retorna las clases disponibles para poner notas a un alumno específico"""
        try:
            with sqlite3.connect(DB_PATH) as conn:
                # Aquí podrías usar una query que filtre por asignaturas que el alumno no tenga ya calificadas
                return conn.execute(SELECT_CLASES_POR_MATRICULA_ALUMNO, (alumno_id,)).fetchall()
        except sqlite3.Error:
            return []