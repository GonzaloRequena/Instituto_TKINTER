import customtkinter as ctk
from tkinter import ttk, messagebox

class DireccionView(ctk.CTkFrame):
    def __init__(self, master, controller):
        super().__init__(master)
        self.controller = controller
        self._init_widgets()
        self.cargar_datos()

    def _init_widgets(self):
        ctk.CTkLabel(self, text="Gestión de Equipo Directivo", font=("Arial", 24, "bold")).pack(pady=20)

        # --- Zona de Formulario ---
        self.form_frame = ctk.CTkFrame(self)
        self.form_frame.pack(fill="x", padx=20, pady=10)

        self.ent_dni = ctk.CTkEntry(self.form_frame, placeholder_text="DNI del Profesor")
        self.ent_dni.pack(side="left", padx=10, pady=10)

        self.combo_cargo = ctk.CTkComboBox(self.form_frame, values=["Director", "Secretario", "Jefe de Estudios"])
        self.combo_cargo.pack(side="left", padx=10, pady=10)

        self.btn_asignar = ctk.CTkButton(self.form_frame, text="Asignar/Actualizar", command=self._asignar)
        self.btn_asignar.pack(side="left", padx=10)

        # --- Tabla de Dirección ---
        self.tabla = ttk.Treeview(self, columns=("DNI", "Nombre", "Apellidos", "Departamento", "Cargo"), show="headings")
        for col in ("DNI", "Nombre", "Apellidos", "Departamento", "Cargo"):
            self.tabla.heading(col, text=col)
        self.tabla.pack(fill="both", expand=True, padx=20, pady=10)

        # --- Botón Quitar ---
        self.btn_quitar = ctk.CTkButton(self, text="Revocar Cargo Seleccionado", fg_color="red", command=self._quitar)
        self.btn_quitar.pack(pady=10)

    def cargar_datos(self):
        for item in self.tabla.get_children():
            self.tabla.delete(item)
        for fila in self.controller.listar_direccion():
            self.tabla.insert("", "end", values=fila)

    def _asignar(self):
        exito, msg = self.controller.asignar_cargo_direccion(self.ent_dni.get(), self.combo_cargo.get())
        if exito:
            messagebox.showinfo("Éxito", msg)
            self.cargar_datos()
        else:
            messagebox.showerror("Error", msg)

    def _quitar(self):
        selected = self.tabla.selection()
        if not selected: return
        dni = self.tabla.item(selected)['values'][0]
        if messagebox.askyesno("Confirmar", f"¿Quitar cargo a DNI {dni}?"):
            exito, msg = self.controller.quitar_cargo_direccion(dni)
            if exito:
                self.cargar_datos()