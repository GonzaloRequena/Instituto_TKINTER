import customtkinter as ctk
from tkinter import ttk, messagebox
from src.control import AlumnoController


class AlumnosView(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master)
        self.controller = AlumnoController()

        self._crear_interfaz()
        # VINCULACIÓN: Al hacer clic en la tabla, se cargan los datos en el formulario
        self.tabla.bind("<<TreeviewSelect>>", self._cargar_seleccion)
        self.cargar_datos()

    def _crear_interfaz(self):
        # Configuración de columnas (1/3 formulario, 2/3 tabla)
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=3)
        self.grid_rowconfigure(0, weight=1)

        # --- PANEL IZQUIERDO: FORMULARIO ---
        self.frame_form = ctk.CTkFrame(self)
        self.frame_form.grid(row=0, column=0, padx=10, pady=10, sticky="nsew")

        ctk.CTkLabel(self.frame_form, text="Nuevo alumno", font=("Arial", 16, "bold")).pack(pady=10)

        self.ent_dni = ctk.CTkEntry(self.frame_form, placeholder_text="DNI")
        self.ent_dni.pack(pady=5, padx=10, fill="x")

        self.ent_nombre = ctk.CTkEntry(self.frame_form, placeholder_text="Nombre")
        self.ent_nombre.pack(pady=5, padx=10, fill="x")

        self.ent_apellidos = ctk.CTkEntry(self.frame_form, placeholder_text="Apellidos")
        self.ent_apellidos.pack(pady=5, padx=10, fill="x")

        self.ent_exp = ctk.CTkEntry(self.frame_form, placeholder_text="Nº Expediente")
        self.ent_exp.pack(pady=5, padx=10, fill="x")

        self.ent_email = ctk.CTkEntry(self.frame_form, placeholder_text="Email")
        self.ent_email.pack(pady=5, padx=10, fill="x")

        self.ent_anio = ctk.CTkEntry(self.frame_form, placeholder_text="Año (ej: 2025-2026)")
        self.ent_anio.insert(0, "2025-2026")  # Valor por defecto
        self.ent_anio.pack(pady=5, padx=10, fill="x")

        # --- BOTONES DE ACCIÓN ---
        self.btn_guardar = ctk.CTkButton(self.frame_form, text="Registrar", command=self._registrar)
        self.btn_guardar.pack(pady=10, padx=10, fill="x")

        self.btn_modificar = ctk.CTkButton(self.frame_form, text="Guardar Cambios", command=self._modificar_alumno)
        self.btn_modificar.pack(pady=5, padx=10, fill="x")

        self.btn_eliminar = ctk.CTkButton(self.frame_form, text="Eliminar seleccionado",
                                          fg_color="#c0392b", hover_color="#e74c3c",
                                          command=self._eliminar_alumno)
        self.btn_eliminar.pack(pady=20, padx=10, fill="x")

        # --- PANEL DERECHO: TABLA ---
        self.frame_tabla = ctk.CTkFrame(self)
        self.frame_tabla.grid(row=0, column=1, padx=10, pady=10, sticky="nsew")

        # Configuración de estilo para la tabla (Treeview)
        style = ttk.Style()
        style.theme_use("default")
        style.configure("Treeview", background="#2b2b2b", foreground="white", fieldbackground="#2b2b2b", borderwidth=0)
        style.map("Treeview", background=[('selected', '#1f538d')])

        self.tabla = ttk.Treeview(self.frame_tabla, columns=("DNI", "Nombre", "Apellidos", "Email", "Expediente", "Año académico"),
                                  show="headings")
        self.tabla.heading("DNI", text="DNI")
        self.tabla.heading("Nombre", text="Nombre")
        self.tabla.heading("Apellidos", text="Apellidos")
        self.tabla.heading("Email", text="Email")
        self.tabla.heading("Expediente", text="Expediente")
        self.tabla.heading("Año académico", text="Año académico")
        self.tabla.pack(fill="both", expand=True, padx=5, pady=5)

    def _registrar(self):
        dni = self.ent_dni.get()
        nom = self.ent_nombre.get()
        ape = self.ent_apellidos.get()
        exp = self.ent_exp.get()
        ema = self.ent_email.get()
        anio = self.ent_anio.get()

        exito, msg = self.controller.registrar_alumno(dni, nom, ape, exp, ema, anio)

        if exito:
            messagebox.showinfo("Éxito", msg)
            self._limpiar_campos()
            self.cargar_datos()
        else:
            messagebox.showerror("Error", msg)

    def cargar_datos(self):
        # Limpiar tabla
        for item in self.tabla.get_children():
            self.tabla.delete(item)

        # Obtener datos del controlador
        alumnos = self.controller.listar_alumnos()
        for alu in alumnos:
            # alu viene como (id, dni, nombre, apellidos, email, num_expediente, año_academico)
            self.tabla.insert("", "end", values=(alu[1], alu[2], alu[3], alu[4], alu[5], alu[6]))

    def _cargar_seleccion(self, event):
        """Rellena el formulario con los datos del alumno seleccionado en la tabla"""
        seleccion = self.tabla.selection()
        if not seleccion:
            return

        # Extraer valores de la fila
        valores = self.tabla.item(seleccion)['values']

        # Limpiar y rellenar Entries
        self._limpiar_campos()
        self.ent_dni.insert(0, valores[0])
        self.ent_nombre.insert(0, valores[1])
        self.ent_apellidos.insert(0, valores[2])
        self.ent_email.insert(0, valores[3])
        self.ent_exp.insert(0, valores[4])
        self.ent_anio.insert(0, valores[5])

        # Desactivar DNI para que no lo editen (ya que es la clave de búsqueda)
        self.ent_dni.configure(state="disabled")

    def _modificar_alumno(self):
        """Llama al controlador para actualizar los datos"""
        # IMPORTANTE: Reactivar temporalmente para leer el valor si se deshabilitó
        self.ent_dni.configure(state="normal")

        dni = self.ent_dni.get()
        nom = self.ent_nombre.get()
        ape = self.ent_apellidos.get()
        ema = self.ent_email.get()

        exito, msg = self.controller.modificar_alumno(dni, nom, ape, ema)

        if exito:
            messagebox.showinfo("Éxito", msg)
            self._limpiar_campos()
            self.cargar_datos()
        else:
            messagebox.showerror("Error", msg)

    def _limpiar_campos(self):
        # 1. Ponemos todo en 'normal' para poder limpiar
        self.ent_dni.configure(state="normal")

        # 2. Borramos el contenido de todos los campos
        self.ent_dni.delete(0, 'end')
        self.ent_nombre.delete(0, 'end')
        self.ent_apellidos.delete(0, 'end')
        self.ent_exp.delete(0, 'end')
        self.ent_email.delete(0, 'end')
        self.ent_anio.delete(0, 'end')

        # 3. Restauramos el valor por defecto del año
        self.ent_anio.insert(0, "2025-2026")

        # 4. Quitamos el foco de cualquier campo para forzar que aparezcan los placeholders
        self.focus()

    def _eliminar_alumno(self):
        # 1. Obtener la fila seleccionada
        seleccion = self.tabla.selection()

        if not seleccion:
            messagebox.showwarning("Atención", "Por favor, selecciona un alumno de la tabla.")
            return

        # 2. Extraer el DNI (que es la primera columna de nuestra tabla)
        item = self.tabla.item(seleccion)
        dni = item['values'][0]

        # 3. Pedir confirmación (¡Importante en borrados!)
        confirmar = messagebox.askyesno(
            "Confirmar borrado",
            f"¿Estás seguro de que deseas eliminar al alumno con DNI: {dni}?\nEsta acción no se puede deshacer."
        )

        if confirmar:
            exito, msg = self.controller.eliminar_alumno(dni)
            if exito:
                messagebox.showinfo("Éxito", msg)
                self.cargar_datos()  # Refrescamos la tabla para que desaparezca
            else:
                messagebox.showerror("Error", msg)