import sqlite3
import os
from config.settings import DB_PATH
from .queries import *


def inicializar_base_de_datos():
    """Crea el archivo .db y las tablas si no existen"""
    try:
        # Asegurar que la carpeta existe (usa la lógica de tu settings.py)
        os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)

        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()

            # 1. Habilitar claves foráneas
            cursor.execute("PRAGMA foreign_keys = ON;")

            # 2. Crear tablas (el orden importa por las FK)
            cursor.execute(CREATE_TABLE_ADMINS)
            cursor.execute(CREATE_TABLE_PERSONAS)
            cursor.execute(CREATE_TABLE_ALUMNOS)
            cursor.execute(CREATE_TABLE_PROFESORES)
            cursor.execute(CREATE_TABLE_AULAS)
            cursor.execute(CREATE_TABLE_MATERIALES)
            cursor.execute(CREATE_TABLE_DIRECCION)
            cursor.execute(CREATE_TABLE_ASIGNATURAS)
            cursor.execute(CREATE_TABLE_CLASES)
            cursor.execute(CREATE_TABLE_NOTAS)
            cursor.execute(CREATE_TABLE_MATRICULAS)

            # 3. Crear usuario administrador por defecto
            cursor.execute(INSERT_DEFAULT_ADMIN)

            conn.commit()
            print(f"✓ Base de datos inicializada en: {DB_PATH}")

    except sqlite3.Error as e:
        print(f"❌ Error al inicializar la base de datos: {e}")


if __name__ == "__main__":
    # Permite probar el script por separado
    inicializar_base_de_datos()