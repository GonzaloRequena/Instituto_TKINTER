Desarrollar una aplicación en Python usando Custom Tkinter para gestionar la información y actividades de un instituto. La aplicación debe permitir gestionar a las personas (alumnado, profesorado y dirección del centro), aulas, materiales, asignaturas, clases y convocatorias. Se debe implementar una base de datos con sqlite3 para almacenar toda la información y controlar errores en las operaciones.

Hecho por Gonzalo Requena Eslava

Estructura del proyecto:

PROYECTO_INSTITUTO/
│
├── main.py                 # Inicializa DB, lanza Login -> MainView
├── README.md               # Documentación del proyecto
├── .gitignore
├── requirements.txt        # Lista de dependencias
├── importar_datos.json     # Archivo JSON con datos de ejemplo para carga inicial
├── notas.txt                # Archivo de texto con las calificaciones exportadas
├── config/
│   ├── __init__.py         # Expone DB_PATH, ICON_PATH
│   └── settings.py         # Configuraciones generales
├── database/
│   ├── __init__.py         # Expone inicializar_base_de_datos y queries
│   ├── instituto.db        # Archivo de la base de datos SQLite
│   ├── queries.py          # Contiene todas las consultas SQL
│   └── carga_inicial_db.py # Script para carga inicial de datos
├── src/
│   ├── model/
│   │   ├── __init__.py         # Expone Persona, Alumno, Profesor, Aula, etc.
│   │   ├── persona.py          # Clase base Persona
│   │   ├── alumno.py           # Clase Alumno que hereda de Persona
│   │   ├── alumno_model.py     # Lógica específica del modelo Alumno
│   │   ├── profesor.py         # Clase Profesor que hereda de Persona
│   │   ├── profesor_model.py   # Lógica específica del modelo Profesor
│   │   ├── aula.py             # Clase Aula
│   │   ├── material.py         # Clase Material de las aulas
│   │   ├── admin_model.py      # Clase Admin para logearse
│   │   ├── asignatura.py       # Clase Asignatura
│   │   ├── asignatura_model.py # Lógica específica del modelo Asignatura
│   │   ├── calificacion.py     # Clase Calificación
│   │   ├── calificacion_model.py # Lógica específica del modelo Calificación
│   │   ├── clase.py            # Clase Clase
│   │   ├── clase_model.py      # Lógica específica del modelo Clase
│   │   ├── direccion.py        # Clase Dirección del centro
│   │   └── direccion_model.py  # Lógica específica del modelo Dirección
│   ├── control/
│   │   ├── __init__.py                 # Expone todos los controladores y JSONImporter
│   │   ├── login_controller.py         # Controlador para la lógica de login
│   │   ├── alumno_controller.py        # Controlador para la lógica del alumnado
│   │   ├── profesor_controller.py      # Controlador para la lógica del profesorado
│   │   ├── aula_controller.py          # Controlador para la lógica de las aulas
│   │   ├── asignatura_controller.py    # Controlador para la lógica de las asignaturas
│   │   ├── calificacion_controller.py  # Controlador para la lógica de las calificaciones
│   │   ├── clase_controller.py         # Controlador para la lógica de las clases
│   │   ├── direccion_controller.py     # Controlador para la lógica de la dirección del centro
│   │   └── json_importer.py            # Clase para importar datos desde JSON
│   └── views/
│       ├── __init__.py             # Expone LoginView, MainView, etc.
│       ├── login_view.py           # Vista para la pantalla de login
│       ├── main_view.py            # Vista principal tras el login
│       ├── alumnos_view.py         # Vista para gestionar alumnado
│       ├── profesores_view.py      # Vista para gestionar profesorado
│       ├── calificaciones_view.py  # Vista para gestionar calificaciones
│       ├── direccion_view.py       # Vista para gestionar la dirección del centro
│       └── aulas_view.py           # Vista para gestionar aulas
├── utils/
│   ├── __init__.py         # Expone validadores
│   └── validators.py       # Funciones de validación de datos
└── resources/              # Carpeta para iconos o imágenes
    └── icons/
        └── icono_instituto.ico


Resumen de tablas de la base de datos:

Tabla                       Descripción                                               Campos Clave

personas            Almacena datos comunes de todos los usuarios.           id (PK), dni (Unique), rol"
alumnos             Datos específicos de alumnos (vinculada a personas).    persona_id (FK), num_expediente"
matrículas          Vincula al alumno con un año académico concreto.        alumno_id (FK), anio_academico"
profesores          Datos específicos de profesores.                        persona_id (FK), departamento"
clases              La tabla central. Une Prof, Aula y Asignatura por año.  id (PK), profesor_id (FK), aula_id, asignatura_id"
calificaciones      Notas de los alumnos.                                   clase_id (FK), alumno_id (FK), nota, convocatoria"