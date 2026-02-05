import customtkinter as ctk
from tkinter import ttk, messagebox
from src.control import AulaController

class AulasView(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master)
        self.controller = AulaController()
        self.aula_seleccionada_id = None

        self._crear_interfaz()
        self._actualizar_lista_aulas()

    def _crear_interfaz(self):
        self.grid_columnconfigure(0, weight=1)  # Panel Aulas
        self.grid_columnconfigure(1, weight=1)  # Panel Materiales
        self.grid_rowconfigure(0, weight=1)

        # --- COLUMNA IZQUIERDA: GESTIÓN DE AULAS ---
        self.frame_aulas = ctk.CTkFrame(self)
        self.frame_aulas.grid(row=0, column=0, padx=10, pady=10, sticky="nsew")

        ctk.CTkLabel(self.frame_aulas, text="Gestión de aulas", font=("Arial", 16, "bold")).pack(pady=10)

        # Formulario Aula
        self.ent_aula_nombre = ctk.CTkEntry(self.frame_aulas, placeholder_text="Nombre del aula (p.ej. 201)")
        self.ent_aula_nombre.pack(pady=5, padx=20, fill="x")
        self.ent_aula_cap = ctk.CTkEntry(self.frame_aulas, placeholder_text="Capacidad")
        self.ent_aula_cap.pack(pady=5, padx=20, fill="x")

        ctk.CTkButton(self.frame_aulas, text="Crear aula", command=self._crear_aula).pack(pady=10)

        # Lista de Aulas (OptionMenu para seleccionar una)
        ctk.CTkLabel(self.frame_aulas, text="Seleccionar aula para ver material:").pack(pady=(20, 0))
        self.menu_aulas = ctk.CTkOptionMenu(self.frame_aulas, values=[], command=self._seleccionar_aula)
        self.menu_aulas.pack(pady=10, padx=20, fill="x")
        self.menu_aulas.set("Selecciona un aula...")

        # --- COLUMNA DERECHA: INVENTARIO ---
        self.frame_material = ctk.CTkFrame(self)
        self.frame_material.grid(row=0, column=1, padx=10, pady=10, sticky="nsew")

        self.lbl_material_titulo = ctk.CTkLabel(self.frame_material, text="Materiales del aula",
                                                font=("Arial", 16, "bold"))
        self.lbl_material_titulo.pack(pady=10)

        # Formulario Material
        self.ent_mat_nombre = ctk.CTkEntry(self.frame_material,
                                           placeholder_text="Nombre del material (p.ej. Proyector)")
        self.ent_mat_nombre.pack(pady=5, padx=20, fill="x")
        # Sub-frame para alinear botones de material horizontalmente
        self.frame_botones_mat = ctk.CTkFrame(self.frame_material, fg_color="transparent")
        self.frame_botones_mat.pack(pady=10, fill="x", padx=20)

        # Botón Añadir
        self.btn_add_mat = ctk.CTkButton(self.frame_botones_mat, text="Añadir material",
                                         command=self._añadir_material, state="disabled",
                                         width=140)
        self.btn_add_mat.pack(side="left", padx=5)

        # Botón Eliminar
        self.btn_del_mat = ctk.CTkButton(self.frame_botones_mat, text="Eliminar material",
                                         fg_color="#c0392b", hover_color="#e74c3c",
                                         command=self._eliminar_material,
                                         width=140)
        self.btn_del_mat.pack(side="left", padx=5)

        # Tabla de materiales
        self.tabla_mat = ttk.Treeview(self.frame_material, columns=("Nombre", "Estado"), show="headings")
        self.tabla_mat.heading("Nombre", text="Nombre")
        self.tabla_mat.heading("Estado", text="Estado")
        self.tabla_mat.pack(fill="both", expand=True, padx=10, pady=10)

    # --- LÓGICA DE AULAS ---
    def _crear_aula(self):
        nom = self.ent_aula_nombre.get()
        cap = self.ent_aula_cap.get()
        if nom and cap:
            exito, msg = self.controller.registrar_aula(nom, cap)
            if exito:
                self._actualizar_lista_aulas()
                self.ent_aula_nombre.delete(0, 'end')
                self.ent_aula_cap.delete(0, 'end')
            else:
                messagebox.showerror("Error", msg)

    def _actualizar_lista_aulas(self):
        self.aulas_data = self.controller.listar_aulas()
        nombres = [a[1] for a in self.aulas_data]
        self.menu_aulas.configure(values=nombres)

    def _seleccionar_aula(self, nombre_aula):
        # Buscar el ID del aula por el nombre seleccionado
        aula = next((a for a in self.aulas_data if a[1] == nombre_aula), None)
        if aula:
            self.aula_seleccionada_id = aula[0]
            self.lbl_material_titulo.configure(text=f"Materiales del aula {nombre_aula}")
            self.btn_add_mat.configure(state="normal")
            self._cargar_materiales()

    # --- LÓGICA DE MATERIALES ---
    def _añadir_material(self):
        nombre = self.ent_mat_nombre.get()
        if nombre and self.aula_seleccionada_id:
            exito, msg = self.controller.añadir_material_a_aula(self.aula_seleccionada_id, nombre, "Nuevo")
            if exito:
                self.ent_mat_nombre.delete(0, 'end')
                self._cargar_materiales()

    def _cargar_materiales(self):
        # 1. Limpiar la tabla actual
        for item in self.tabla_mat.get_children():
            self.tabla_mat.delete(item)

        # 2. Verificar que tenemos un aula seleccionada
        if not self.aula_seleccionada_id:
            return

        # 3. LLAMADA AL CONTROLADOR (Sustituye todo el bloque de SQL anterior)
        materiales = self.controller.obtener_materiales_aula(self.aula_seleccionada_id)

        # 4. Llenar la tabla con los resultados
        for m in materiales:
            # m[0] es el ID, oculto pero necesario para borrar m[1] nombre, m[2] estado
            self.tabla_mat.insert("", "end", iid=m[0], values=(m[1], m[2]))

    def _eliminar_material(self):
        seleccion = self.tabla_mat.selection()
        if not seleccion:
            messagebox.showwarning("Atención", "Selecciona un material de la tabla.")
            return

        # El iid es el id del material que guardamos en _cargar_materiales
        id_material = seleccion[0]

        if messagebox.askyesno("Confirmar", "¿Seguro que quieres eliminar este material?"):
            exito, msg = self.controller.eliminar_material(id_material)
            if exito:
                messagebox.showinfo("Éxito", msg)
                self._cargar_materiales()  # Refrescar la tabla
            else:
                messagebox.showerror("Error", msg)