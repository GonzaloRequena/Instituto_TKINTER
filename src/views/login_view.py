import customtkinter as ctk
from tkinter import messagebox
from config.settings import ICON_PATH
from src.control import LoginController


class LoginView(ctk.CTk):
    def __init__(self, al_tener_exito):
        super().__init__()

        # Guardamos el controlador y el callback para el éxito
        self.controller = LoginController()
        self.callback_exito = al_tener_exito

        # Configuración de la ventana
        self.title("Acceso al Sistema - Instituto")
        self.geometry("400x500")
        self.resizable(False, False)
        self.iconbitmap(ICON_PATH)

        self._crear_interfaz()

    def _crear_interfaz(self):
        # Título principal
        self.label_titulo = ctk.CTkLabel(
            self,
            text="GESTIÓN INSTITUTO",
            font=ctk.CTkFont(size=24, weight="bold")
        )
        self.label_titulo.pack(pady=(50, 30))

        # Frame contenedor para los inputs
        self.frame_login = ctk.CTkFrame(self, fg_color="transparent")
        self.frame_login.pack(pady=10, padx=40, fill="both")

        # Input Usuario
        self.entry_usuario = ctk.CTkEntry(
            self.frame_login,
            placeholder_text="Usuario",
            height=40
        )
        self.entry_usuario.pack(pady=10, fill="x")

        # Input Contraseña
        self.entry_password = ctk.CTkEntry(
            self.frame_login,
            placeholder_text="Contraseña",
            show="*",
            height=40
        )
        self.entry_password.pack(pady=10, fill="x")

        # Botón de Entrar
        self.btn_login = ctk.CTkButton(
            self,
            text="Iniciar Sesión",
            command=self._ejecutar_login,
            height=45,
            font=ctk.CTkFont(size=14, weight="bold")
        )
        self.btn_login.pack(pady=40, padx=40, fill="x")

    def _ejecutar_login(self):
        user = self.entry_usuario.get()
        pw = self.entry_password.get()

        exito, mensaje = self.controller.acceder(user, pw)

        if exito:
            # Si el login es correcto, cerramos esta ventana
            # y llamamos a la función que abre el menú principal
            self.withdraw()
            self.callback_exito()
        else:
            messagebox.showerror("Error de Autenticación", mensaje)