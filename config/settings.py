import os
import sys
from resources import resource_path

# Configuración general de la aplicación
APP_NAME = "Gestion_Instituto_MVC"
APP_VERSION = "1.0.0"
WINDOW_SIZE = "1400x768"
RESIZEABLE_W = True
RESIZEABLE_H = True

# Configuración de Icono
try:
    # Usamos la función resource_path que ya tenías para compatibilidad con .exe
    ICON_PATH = resource_path("resources/icons/icono_exe.ico")
except Exception as e:
    print(f"Error al cargar icono: {e}")
    ICON_PATH = None

def get_db_path() -> str:
    """
    Gestiona la ubicación de la BD:
    - En .exe: Se guarda en AppData/Roaming/Gestion_Instituto_MVC
    - En desarrollo: Se guarda en la carpeta raíz /database
    """
    if getattr(sys, 'frozen', False):
        # Modo Ejecutable (.exe)
        appdata = os.getenv('APPDATA')
        db_dir = os.path.join(appdata, APP_NAME)
    else:
        # Modo Desarrollo (PyCharm)
        db_dir = os.path.join(os.path.abspath("."), "database")

    os.makedirs(db_dir, exist_ok=True)
    return os.path.join(db_dir, "instituto.db")

DB_PATH = get_db_path()

# Debug para consola
if __name__ == "__main__":
    print(f"Base de datos ubicada en: {DB_PATH}")