import customtkinter as ctk
from database import inicializar_base_de_datos
from src.views import LoginView, MainView

def iniciar_aplicacion():
    # Inicializamos la base de datos y creamos las tablas
    inicializar_base_de_datos()

    # Configuración estética
    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("blue")

    def abrir_menu_principal():
        """Cierra el login y lanza la aplicación principal"""
        app_login.withdraw()
        print("¡Login exitoso! Abriendo menú principal...")
        main_app = MainView()
        main_app.mainloop()

    # Hacer el Login
    app_login = LoginView(al_tener_exito=abrir_menu_principal)
    app_login.mainloop()

if __name__ == "__main__":
    iniciar_aplicacion()