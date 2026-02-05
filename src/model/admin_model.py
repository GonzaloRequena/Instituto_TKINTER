import sqlite3
from config.settings import DB_PATH

class AdminModel:
    def verificar_credenciales(self, usuario, password):
        """Verifica las credenciales del administrador"""
        try:
            with sqlite3.connect(DB_PATH) as conn:
                cursor = conn.cursor()
                # Buscamos al admin por usuario y contraseña
                query = "SELECT id FROM administradores WHERE usuario = ? AND password = ?"
                cursor.execute(query, (usuario, password))
                return cursor.fetchone() is not None
        except sqlite3.Error as e:
            print(f"Error en login: {e}")
            return False