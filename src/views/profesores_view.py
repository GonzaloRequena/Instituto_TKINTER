import customtkinter as ctk
from tkinter import ttk, messagebox
from src.control import ProfesorController


class ProfesoresView(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master)
        self.controller = ProfesorController()

        self._crear_interfaz()
        # VINCULACIÓN: Al hacer clic en la tabla, se cargan los datos en el formulario
        self.tabla.bind("<<TreeviewSelect>>", self._cargar_seleccion)
        self.cargar_datos()

    def _crear_interfaz(self):
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=3)
        self.grid_rowconfigure(0, weight=1)

        # Formulario
        self.frame_form = ctk.CTkFrame(self)
        self.frame_form.grid(row=0, column=0, padx=10, pady=10, sticky="nsew")

        ctk.CTkLabel(self.frame_form, text="Nuevo Profesor", font=("Arial", 16, "bold")).pack(pady=10)

        self.ent_dni = ctk.CTkEntry(self.frame_form, placeholder_text="DNI")
        self.ent_dni.pack(pady=5, padx=10, fill="x")
        self.ent_nombre = ctk.CTkEntry(self.frame_form, placeholder_text="Nombre")
        self.ent_nombre.pack(pady=5, padx=10, fill="x")
        self.ent_apellidos = ctk.CTkEntry(self.frame_form, placeholder_text="Apellidos")
        self.ent_apellidos.pack(pady=5, padx=10, fill="x")
        self.ent_dep = ctk.CTkEntry(self.frame_form, placeholder_text="Departamento")
        self.ent_dep.pack(pady=5, padx=10, fill="x")
        self.ent_email = ctk.CTkEntry(self.frame_form, placeholder_text="Email")
        self.ent_email.pack(pady=5, padx=10, fill="x")

        # --- BOTONES DE ACCIÓN ---
        ctk.CTkButton(self.frame_form, text="Registrar Profesor", command=self._registrar).pack(pady=10, padx=10,
                                                                                                fill="x")
        self.btn_modificar = ctk.CTkButton(self.frame_form, text="Guardar Cambios", command=self._modificar_profesor)
        self.btn_modificar.pack(pady=5, padx=10, fill="x")

        self.btn_eliminar = ctk.CTkButton(
            self.frame_form,
            text="Eliminar Seleccionado",
            fg_color="#c0392b",
            hover_color="#a93226",
            command=self._eliminar_profesor
        )
        self.btn_eliminar.pack(pady=20, padx=10, fill="x")

        # Tabla
        self.frame_tabla = ctk.CTkFrame(self)
        self.frame_tabla.grid(row=0, column=1, padx=10, pady=10, sticky="nsew")

        self.tabla = ttk.Treeview(self.frame_tabla, columns=("DNI", "Nombre", "Apellidos", "Email", "Departamento"),
                                  show="headings")
        self.tabla.heading("DNI", text="DNI")
        self.tabla.heading("Nombre", text="Nombre")
        self.tabla.heading("Apellidos", text="Apellidos")
        self.tabla.heading("Email", text="Email")
        self.tabla.heading("Departamento", text="Departamento")
        self.tabla.pack(fill="both", expand=True, padx=5, pady=5)

    def _registrar(self):
        exito, msg = self.controller.registrar_profesor(
            self.ent_dni.get(), self.ent_nombre.get(), self.ent_apellidos.get(),
            self.ent_dep.get(), self.ent_email.get()
        )
        if exito:
            messagebox.showinfo("Éxito", msg)
            self._limpiar_campos()
            self.cargar_datos()
        else:
            messagebox.showerror("Error", msg)

    def cargar_datos(self):
        for item in self.tabla.get_children(): self.tabla.delete(item)
        for p in self.controller.listar_profesores():
            self.tabla.insert("", "end", values=(p[1], p[2], p[3], p[4], p[5]))

    def _cargar_seleccion(self, event):
        seleccion = self.tabla.selection()
        if not seleccion: return

        valores = self.tabla.item(seleccion)['values']
        self._limpiar_campos()

        self.ent_dni.insert(0, valores[0])
        self.ent_nombre.insert(0, valores[1])
        self.ent_apellidos.insert(0, valores[2])
        self.ent_email.insert(0, valores[3])
        self.ent_dep.insert(0, valores[4])

        self.ent_dni.configure(state="disabled")

    def _modificar_profesor(self):
        self.ent_dni.configure(state="normal")
        dni = self.ent_dni.get()

        exito, msg = self.controller.modificar_profesor(
            dni,
            self.ent_nombre.get(),
            self.ent_apellidos.get(),
            self.ent_email.get(),
            self.ent_dep.get()
        )

        if exito:
            messagebox.showinfo("Éxito", msg)
            self.cargar_datos()
            self._limpiar_campos()
        else:
            messagebox.showerror("Error", msg)

    def _limpiar_campos(self):
        # Aseguramos estado normal para poder borrar
        self.ent_dni.configure(state="normal")

        self.ent_dni.delete(0, 'end')
        self.ent_nombre.delete(0, 'end')
        self.ent_apellidos.delete(0, 'end')
        self.ent_dep.delete(0, 'end')
        self.ent_email.delete(0, 'end')

        # Quitamos el foco para que se vean los placeholders
        self.focus()

    def _eliminar_profesor(self):
        seleccion = self.tabla.selection()
        if not seleccion:
            messagebox.showwarning("Atención", "Selecciona un profesor de la tabla.")
            return

        valores = self.tabla.item(seleccion)['values']
        dni_a_borrar = valores[0]

        if messagebox.askyesno("Confirmar", f"¿Borrar profesor con DNI {dni_a_borrar}?"):
            exito, msg = self.controller.eliminar_profesor(dni_a_borrar)
            if exito:
                messagebox.showinfo("Éxito", msg)
                self.cargar_datos()
            else:
                messagebox.showerror("Error", msg)