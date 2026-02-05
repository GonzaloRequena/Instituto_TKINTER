from tkinter import messagebox

import customtkinter as ctk
import tkinter as tk
from config.settings import APP_NAME, APP_VERSION, ICON_PATH, WINDOW_SIZE, RESIZEABLE_W, RESIZEABLE_H
from .alumnos_view import AlumnosView
from .direccion_view import DireccionView
from .profesores_view import ProfesoresView
from .aulas_view import AulasView
from tkinter import filedialog
from src.control import JSONImporter
from .calificaciones_view import CalificacionesView
from src.control import CalificacionController
from src.control import DireccionController

class MainView(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title(f"{APP_NAME} - v{APP_VERSION}")
        self.geometry(WINDOW_SIZE)
        self.iconbitmap(ICON_PATH)
        self.resizable(RESIZEABLE_W, RESIZEABLE_H)

        # Configurar el layout (Grid 1x2: Menú lateral y Contenido)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self._configurar_menu_superior()
        self._crear_sidebar()
        self._crear_contenedor_principal()

    def _configurar_menu_superior(self):
        # En CustomTkinter se usa el Menu de tkinter estándar para la barra superior
        barra_menus = tk.Menu(self)

        # 1. Menú Archivo / Aplicación
        menu_archivo = tk.Menu(barra_menus, tearoff=0)
        menu_archivo.add_command(label="Importar Materiales (JSON)", command=self._ejecutar_importacion)
        menu_archivo.add_separator()
        menu_archivo.add_command(label="Cerrar Aplicación", command=self.quit)

        # 2. Menú Vistas (Opcional, pero queda muy bien)
        menu_vistas = tk.Menu(barra_menus, tearoff=0)
        menu_vistas.add_command(label="Alumnado", command=self._mostrar_alumnos)
        menu_vistas.add_command(label="Profesorado", command=self._mostrar_profesores)
        menu_vistas.add_command(label="Equipo Directivo", command=self._mostrar_direccion)
        menu_vistas.add_command(label="Aulas / Materiales", command=self._mostrar_aulas)
        menu_vistas.add_command(label="Calificaciones", command=self._mostrar_calificaciones)

        # Añadimos los menús a la barra
        barra_menus.add_cascade(label="Archivo", menu=menu_archivo)
        barra_menus.add_cascade(label="Vistas", menu=menu_vistas)

        # Configuramos la ventana para que use esta barra
        self.config(menu=barra_menus)

    def _crear_sidebar(self):
        self.sidebar_frame = ctk.CTkFrame(self, width=200, corner_radius=0)
        self.sidebar_frame.grid(row=0, column=0, sticky="nsew")

        self.logo_label = ctk.CTkLabel(
            self.sidebar_frame,
            text="INSTITUTO",
            font=ctk.CTkFont(size=20, weight="bold")
        )
        self.logo_label.pack(pady=20, padx=20)

        # Botones del menú
        # Botón para Alumnos
        self.btn_alumnos = ctk.CTkButton(
            self.sidebar_frame, text="Alumnado", command=self._mostrar_alumnos
        )
        self.btn_alumnos.pack(pady=10, padx=20)

        # Botón para Profesorado
        self.btn_profesores = ctk.CTkButton(
            self.sidebar_frame, text="Profesorado", command=self._mostrar_profesores
        )
        self.btn_profesores.pack(pady=10, padx=20)

        # Botón para Equipo Directivo
        self.btn_direccion = ctk.CTkButton(
            self.sidebar_frame, text="Equipo Directivo", command=self._mostrar_direccion
        )
        self.btn_direccion.pack(pady=10, padx=20)

        # Botón para Aulas y Materiales
        self.btn_aulas = ctk.CTkButton(
            self.sidebar_frame, text="Aulas / Materiales", command=self._mostrar_aulas
        )
        self.btn_aulas.pack(pady=10, padx=20)

        # Botón para Calificaciones
        self.btn_calificaciones = ctk.CTkButton(
            self.sidebar_frame, text="Calificaciones", command=self._mostrar_calificaciones
        )
        self.btn_calificaciones.pack(pady=10, padx=20)

        # Botón Salir al final
        self.btn_salir = ctk.CTkButton(
            self.sidebar_frame, text="Cerrar Aplicación", fg_color="red", hover_color="#990000", command=self.quit
        )
        self.btn_salir.pack(side="bottom", pady=20, padx=20)

        # Botón para importar archivo JSON
        self.btn_importar = ctk.CTkButton(
            self.sidebar_frame,
            text="Importar JSON",
            fg_color="#2c3e50",
            command=self._ejecutar_importacion
        )
        self.btn_importar.pack(side="bottom", pady=10, padx=20)

        # Botón de emergencia para resetear la bbdd entera y vaciarla en caso de problemas
        # ctk.CTkButton(self.sidebar_frame, text="RESET TOTAL DB", fg_color="red",
        #               command=self._reset_absoluto_db).pack(side="bottom", pady=20)

    def _crear_contenedor_principal(self):
        """Espacio donde se cargarán las diferentes vistas (Alumnos, Calificaciones, etc.)"""
        self.main_container = ctk.CTkFrame(self, corner_radius=10)
        self.main_container.grid(row=0, column=1, padx=20, pady=20, sticky="nsew")

        self.bienvenida_label = ctk.CTkLabel(
            self.main_container,
            text="Bienvenido al Sistema de Gestión Escolar\nSeleccione una opción del menú lateral",
            font=ctk.CTkFont(size=16)
        )
        self.bienvenida_label.pack(expand=True)

    def _mostrar_alumnos(self):
        # Limpiamos el contenedor actual
        for widget in self.main_container.winfo_children():
            widget.destroy()

        # Cargamos la vista de alumnos
        self.vista_alumnos = AlumnosView(self.main_container)
        self.vista_alumnos.pack(fill="both", expand=True)

    def _mostrar_profesores(self):
        for widget in self.main_container.winfo_children():
            widget.destroy()
        self.vista_profesores = ProfesoresView(self.main_container)
        self.vista_profesores.pack(fill="both", expand=True)

    def _mostrar_direccion(self):
        for widget in self.main_container.winfo_children():
            widget.destroy()
        ctrl = DireccionController()
        self.vista_direccion = DireccionView(self.main_container, ctrl)
        self.vista_direccion.pack(fill="both", expand=True)

    def _mostrar_aulas(self):
        for widget in self.main_container.winfo_children():
            widget.destroy()
        self.vista_aulas = AulasView(self.main_container)
        self.vista_aulas.pack(fill="both", expand=True)

    def _mostrar_calificaciones(self):
        for widget in self.main_container.winfo_children():
            widget.destroy()
        controlador = CalificacionController()
        controlador.cargar_alumnos()  # Preparamos la lista para navegación

        self.vista_calificaciones = CalificacionesView(self.main_container, controlador)
        self.vista_calificaciones.pack(fill="both", expand=True)

    def _ejecutar_importacion(self):
        ruta = filedialog.askopenfilename(filetypes=[("Archivos JSON", "*.json")])
        if ruta:
            importer = JSONImporter()
            exito, mensaje = importer.importar_desde_archivo(ruta)
            if exito:
                messagebox.showinfo("Importación", mensaje)
                # Para no tener que recargar manualmente cada vista, buscamos si tienen método de carga
                # de datos para refrescar la vista tras importar
                for widget in self.main_container.winfo_children():
                    # Si el widget tiene el método de cargar datos, lo ejecutamos
                    if hasattr(widget, "cargar_datos"):
                        widget.cargar_datos()
            else:
                messagebox.showerror("Error", mensaje)

    # Para hacer reset de toda la bbdd (descomentar si hace falta)
    # def _reset_absoluto_db(self):
    #     import sqlite3
    #     from config.settings import DB_PATH
    #     try:
    #         conn = sqlite3.connect(DB_PATH)
    #         cursor = conn.cursor()
    #         # Esto borra TODO de forma agresiva
    #         cursor.execute("DELETE FROM alumnos")
    #         cursor.execute("DELETE FROM profesores")
    #         cursor.execute("DELETE FROM personas")
    #         conn.commit()
    #         conn.close()
    #         messagebox.showinfo("Bomba atómica", "Base de datos vaciada desde la APP")
    #     except Exception as e:
    #         messagebox.showerror("Error", f"No se pudo limpiar: {e}")