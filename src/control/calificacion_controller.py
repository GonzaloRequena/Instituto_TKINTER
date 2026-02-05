import sqlite3

from config.settings import DB_PATH, APP_NAME
from database.queries import SELECT_EXPORTACION, SELECT_INFO_CLASES, INSERT_CALIFICACION
from src.model import CalificacionModel, AlumnoModel


class CalificacionController:
    def __init__(self):
        self.model = CalificacionModel()
        self.alumno_model = AlumnoModel()
        self.lista_alumnos = []
        self.indice_actual = 0

    def cargar_alumnos(self):
        """Prepara la lista de alumnos para la navegación Siguiente/Anterior"""
        self.lista_alumnos = self.alumno_model.obtener_alumnos()
        self.indice_actual = 0
        return self.get_alumno_actual()

    def get_alumno_actual(self):
        # Verificamos que la lista no esté vacía antes de acceder al índice
        if self.lista_alumnos and len(self.lista_alumnos) > 0:
            if 0 <= self.indice_actual < len(self.lista_alumnos):
                return self.lista_alumnos[self.indice_actual]
        return None

    def siguiente_alumno(self):
        if self.indice_actual < len(self.lista_alumnos) - 1:
            self.indice_actual += 1
        return self.get_alumno_actual()

    def anterior_alumno(self):
        if self.indice_actual > 0:
            self.indice_actual -= 1
        return self.get_alumno_actual()

    def listar_notas_alumno(self, alumno_id):
        return self.model.obtener_notas_alumno(alumno_id)

    def exportar_informe_notas(self):
        """Genera un archivo .txt con las notas ordenadas por apellido."""
        from tkinter import filedialog

        ruta = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Archivo de texto", "*.txt")],
            title="Guardar Informe de Calificaciones"
        )

        if not ruta: return

        try:
            # Consulta que une todo lo necesario para el informe
            with sqlite3.connect(DB_PATH) as conn:
                datos = conn.execute(SELECT_EXPORTACION).fetchall()

            with open(ruta, 'w', encoding='utf-8') as f:
                f.write(f"INFORME ACADÉMICO - {APP_NAME}\n")
                f.write("=" * 110 + "\n")
                f.write(f"{'ALUMNO':<30} | {'AÑO':<12} | {'ASIGNATURA':<25} | {'CONV.':<15} | {'NOTA'}\n")
                f.write("-" * 110 + "\n")

                for d in datos:
                    # d[0]=Apellidos, d[1]=Nombre, d[2]=Asig, d[3]=Año, d[4]=Conv, d[5]=Nota
                    alumno = f"{d[0]}, {d[1]}"
                    asignatura = d[2]
                    anio = d[3]
                    conv = d[4]
                    nota = d[5]

                    f.write(f"{alumno[:30]:<30} | {anio:<12} | {asignatura[:25]:<25} | {conv:<15} | {nota:<5}\n")

            return True, "Informe generado con éxito."
        except Exception as e:
            return False, f"Error al exportar: {e}"

    def listar_clases_disponibles(self):
        """Retorna todas las clases configuradas para el desplegable de notas"""
        try:
            with sqlite3.connect(DB_PATH) as conn:
                # Usamos la query que ya tienes en queries.py que hace los JOINs
                return conn.execute(SELECT_INFO_CLASES).fetchall()
        except sqlite3.Error:
            return []

    def guardar_calificacion(self, alumno_id, clase_id, convocatoria, nota):
        """Valida y guarda la nota en la base de datos"""
        try:
            # 1. Validación de rango de nota
            valor_nota = float(nota)
            if not (0 <= valor_nota <= 10):
                return False, "La nota debe estar entre 0 y 10."

            # 2. Guardar en BD
            with sqlite3.connect(DB_PATH) as conn:
                cursor = conn.cursor()
                cursor.execute(INSERT_CALIFICACION, (alumno_id, clase_id, convocatoria, valor_nota))
                conn.commit()
                return True, "Calificación registrada con éxito."

        except ValueError:
            return False, "La nota debe ser un número válido (ej: 7.5)."
        except sqlite3.IntegrityError:
            return False, "Este alumno ya tiene una nota en esa asignatura y convocatoria."
        except sqlite3.Error as e:
            return False, f"Error de base de datos: {e}"

    def borrar_calificacion(self, nota_id):
        if self.model.eliminar_nota(nota_id):
            return True, "Calificación eliminada."
        return False, "Error al eliminar la calificación."

    def listar_clases_aptas_alumno(self, alumno_id):
        """Retorna las clases disponibles para poner notas a un alumno específico"""
        return self.model.listar_clases_aptas_alumno(alumno_id)
