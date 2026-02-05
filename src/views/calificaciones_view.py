import sqlite3

import customtkinter as ctk
from tkinter import ttk, messagebox

from config.settings import DB_PATH
from database.queries import SELECT_EXPORTACION


class CalificacionesView(ctk.CTkFrame):
    def __init__(self, master, controller):
        super().__init__(master)
        self.controller = controller
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)  # El área de la tabla se expande

        self._init_widgets()
        self._cargar_datos_alumno_actual()

    def _init_widgets(self):
        # --- PANEL SUPERIOR: FICHA ALUMNO ---
        self.panel_alumno = ctk.CTkFrame(self)
        self.panel_alumno.grid(row=0, column=0, padx=20, pady=10, sticky="ew")

        self.lbl_nombre = ctk.CTkLabel(self.panel_alumno, text="Alumno: ---", font=("Arial", 16, "bold"))
        self.lbl_nombre.pack(side="left", padx=20, pady=10)

        self.lbl_dni = ctk.CTkLabel(self.panel_alumno, text="DNI: ---", font=("Arial", 16, "bold"))
        self.lbl_dni.pack(side="left", padx=20, pady=10)

        self.lbl_anio = ctk.CTkLabel(self.panel_alumno, text="Año académico: ---", font=("Arial", 16, "bold"))
        self.lbl_anio.pack(side="left", padx=20, pady=10)

        self.lbl_expediente = ctk.CTkLabel(self.panel_alumno, text="Exp: ---", font=("Arial", 16, "bold"))
        self.lbl_expediente.pack(side="left", padx=20)

        # Botones de navegación
        self.btn_sig = ctk.CTkButton(self.panel_alumno, text="Siguiente >", width=80, command=self._siguiente)
        self.btn_sig.pack(side="right", padx=20)

        self.btn_ant = ctk.CTkButton(self.panel_alumno, text="< Anterior", width=80, command=self._anterior)
        self.btn_ant.pack(side="right", padx=5)

        # --- PANEL CENTRAL: TABLA (Treeview) ---
        # Configuramos el estilo para que el Treeview no desentone con CustomTkinter
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Treeview", background="#2b2b2b", foreground="white", fieldbackground="#2b2b2b", borderwidth=0)
        style.map("Treeview", background=[('selected', '#1f538d')])

        self.tabla = ttk.Treeview(self, columns=("Asignatura", "Año", "Convocatoria", "Nota"), show="headings")
        self.tabla.heading("Asignatura", text="Asignatura")
        self.tabla.heading("Año", text="Año Académico")
        self.tabla.heading("Convocatoria", text="Convocatoria")
        self.tabla.heading("Nota", text="Nota")
        self.tabla.grid(row=1, column=0, padx=20, pady=10, sticky="nsew")

        # --- PANEL INFERIOR: ACCIONES ---
        self.panel_acciones = ctk.CTkFrame(self, fg_color="transparent")
        self.panel_acciones.grid(row=2, column=0, padx=20, pady=10, sticky="ew")

        self.btn_anadir = ctk.CTkButton(self.panel_acciones, text="Añadir Nota", command=self._abrir_dialogo_nota)
        self.btn_anadir.pack(side="left", padx=10)

        self.btn_borrar_nota = ctk.CTkButton(self.panel_acciones, text="Eliminar Nota", fg_color="#c0392b",
                                             command=self._eliminar_nota_seleccionada)
        self.btn_borrar_nota.pack(side="left", padx=10)

        self.btn_exportar = ctk.CTkButton(self.panel_acciones, text="Exportar Notas", fg_color="#27ae60",
                                          hover_color="#219150", command=self.controller.exportar_informe_notas)
        self.btn_exportar.pack(side="right")

    def _cargar_datos_alumno_actual(self):
        alumno = self.controller.get_alumno_actual()
        if alumno:
            # 1. Datos básicos del alumno
            # alumno: (id, dni, nombre, apellidos, email, expediente, anio_matricula)
            nombre_completo = f"{alumno[2]} {alumno[3]}"
            self.lbl_nombre.configure(text=f"Alumno: {nombre_completo}")
            self.lbl_dni.configure(text=f"DNI: {alumno[1]}")

            # Manejo de seguridad por si el alumno no tiene matrícula asignada aún
            anio_texto = alumno[6] if len(alumno) > 6 and alumno[6] else "No matriculado"
            self.lbl_anio.configure(text=f"Año académico: {anio_texto}")
            self.lbl_expediente.configure(text=f"Exp: {alumno[5]}")

            # 2. Refrescar la tabla de notas que ya tiene
            self._refrescar_tabla_notas(alumno[0])

        else:
            self.lbl_nombre.configure(text="No hay alumnos registrados")

    def _refrescar_tabla_notas(self, alumno_id):
        # Limpiar tabla
        for item in self.tabla.get_children():
            self.tabla.delete(item)

        # Obtener notas mediante el controlador
        notas = self.controller.listar_notas_alumno(alumno_id)
        for n in notas:
            # n[0] es el ID de la nota, que nos hace falta para borrarla, pero sólo mostramos del 1 en adelante
            self.tabla.insert("", "end", iid=n[0], values=(n[1], n[2], n[3], n[4]))

    def _siguiente(self):
        self.controller.siguiente_alumno()
        self._cargar_datos_alumno_actual()

    def _anterior(self):
        self.controller.anterior_alumno()
        self._cargar_datos_alumno_actual()

    def _abrir_dialogo_nota(self):
        alumno = self.controller.get_alumno_actual()
        if not alumno:
            messagebox.showwarning("Atención", "No hay un alumno seleccionado.")
            return

        # Crear una ventana popup (ctk.CTkToplevel)
        dialogo = ctk.CTkToplevel(self)
        dialogo.title("Registrar Calificación")
        dialogo.geometry("400x450")
        dialogo.attributes("-topmost", True)  # Que aparezca encima de todo

        # Selector de Clase (Asignatura + Año)
        ctk.CTkLabel(dialogo, text="Seleccionar Asignatura:").pack(pady=(20, 0))
        # Obtenemos solo las clases que coinciden con el año del alumno
        clases = self.controller.listar_clases_aptas_alumno(alumno[0])

        print(f"DEBUG: Buscando clases para Alumno ID {alumno[0]} con año {alumno[6]}")
        print(f"DEBUG: Clases encontradas: {clases}")

        # Verificación de seguridad para evitar el error 'bool' object is not subscriptable
        if not isinstance(clases, list) or not clases:
            messagebox.showwarning("Sin clases", f"No hay clases configuradas para el año {alumno[6]}.")
            dialogo.destroy()
            return

        nombres_clases = [c[1] for c in clases]
        combo_clase = ctk.CTkComboBox(dialogo, values=nombres_clases, width=250)
        combo_clase.pack(pady=10)

        # Selector de Convocatoria
        ctk.CTkLabel(dialogo, text="Convocatoria:").pack(pady=(10, 0))
        combo_conv = ctk.CTkComboBox(dialogo, values=["1ª Eva", "2ª Eva", "Final", "Extraordinaria"])
        combo_conv.pack(pady=10)

        # Entrada de Nota
        ctk.CTkLabel(dialogo, text="Nota (0-10):").pack(pady=5)
        ent_nota = ctk.CTkEntry(dialogo)
        ent_nota.pack(pady=5)

        def guardar():
            # Validación básica de selección
            seleccion = combo_clase.get()
            if seleccion not in nombres_clases:
                messagebox.showerror("Error", "Por favor, seleccione una asignatura válida de la lista.")
                return

            # Obtener el ID de la clase seleccionada
            clase_id = clases[nombres_clases.index(seleccion)][0]

            exito, msg = self.controller.guardar_calificacion(
                alumno_id=alumno[0],
                clase_id=clase_id,
                convocatoria=combo_conv.get(),
                nota=ent_nota.get()
            )

            if exito:
                messagebox.showinfo("Éxito", msg)
                self._refrescar_tabla_notas(alumno[0])
                dialogo.destroy()
            else:
                messagebox.showerror("Error", msg)

        self.btn_confirmar = ctk.CTkButton(
            dialogo,
            text="Guardar Nota",
            fg_color="#27ae60",
            hover_color="#219150",
            command=guardar
        )
        self.btn_confirmar.pack(pady=25)

    def _eliminar_nota_seleccionada(self):
        seleccion = self.tabla.selection()
        if not seleccion:
            messagebox.showwarning("Atención", "Selecciona una nota de la tabla.")
            return

        # Recuperamos el ID que guardamos en el 'iid'
        id_nota = seleccion[0]

        if messagebox.askyesno("Confirmar", "¿Seguro que quieres borrar esta nota?"):
            exito, msg = self.controller.borrar_calificacion(id_nota)
            if exito:
                messagebox.showinfo("Éxito", msg)
                # Refrescamos la tabla para que desaparezca
                alumno = self.controller.get_alumno_actual()
                self._refrescar_tabla_notas(alumno[0])
            else:
                messagebox.showerror("Error", msg)