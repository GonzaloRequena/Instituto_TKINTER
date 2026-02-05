# --- CREACIÓN DE TABLAS ---

CREATE_TABLE_ADMINS = '''
    CREATE TABLE IF NOT EXISTS administradores (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        usuario TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL
    )
'''

CREATE_TABLE_PERSONAS = '''
    CREATE TABLE IF NOT EXISTS personas (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        dni TEXT UNIQUE NOT NULL,
        nombre TEXT NOT NULL,
        apellidos TEXT NOT NULL,
        email TEXT,
        rol TEXT CHECK(rol IN ('alumno', 'profesor', 'direccion')) NOT NULL
    )
'''

CREATE_TABLE_ALUMNOS = '''
    CREATE TABLE IF NOT EXISTS alumnos (
        persona_id INTEGER PRIMARY KEY,
        num_expediente TEXT UNIQUE NOT NULL,
        FOREIGN KEY (persona_id) REFERENCES personas(id) ON DELETE CASCADE
    )
'''

# --- INSERT INICIAL PARA PRUEBAS ---
# Usuario: admin | Pass: admin123
INSERT_DEFAULT_ADMIN = '''
    INSERT OR IGNORE INTO administradores (usuario, password) 
    VALUES ('admin', 'admin123')
'''

# --- QUERIES DE LOGIN ---
SELECT_ADMIN_LOGIN = "SELECT id FROM administradores WHERE usuario = ? AND password = ?"

# --- QUERIES DE ALUMNOS ---

# Insertar en personas (necesitamos el lastrowid después)
INSERT_PERSONA = '''
    INSERT INTO personas (dni, nombre, apellidos, email, rol)
    VALUES (?, ?, ?, ?, ?)
'''

# Insertar en alumnos usando el ID de la persona
INSERT_ALUMNO = '''
    INSERT INTO alumnos (persona_id, num_expediente)
    VALUES (?, ?)
'''

# Obtener todos los alumnos (JOIN de ambas tablas)
SELECT_ALL_ALUMNOS = '''
    SELECT p.id, p.dni, p.nombre, p.apellidos, p.email, a.num_expediente, m.anio_academico
    FROM personas p
    JOIN alumnos a ON p.id = a.persona_id
    LEFT JOIN matriculas m ON p.id = m.alumno_id
    WHERE p.rol = 'alumno'
'''

# --- QUERIES DE PROFESORES ---
CREATE_TABLE_PROFESORES = '''
    CREATE TABLE IF NOT EXISTS profesores (
        persona_id INTEGER PRIMARY KEY,
        departamento TEXT NOT NULL,
        FOREIGN KEY (persona_id) REFERENCES personas(id) ON DELETE CASCADE
    )
'''

INSERT_PROFESOR = '''
    INSERT INTO profesores (persona_id, departamento)
    VALUES (?, ?)
'''

SELECT_ALL_PROFESORES = '''
    SELECT p.id, p.dni, p.nombre, p.apellidos, p.email, pr.departamento
    FROM personas p
    JOIN profesores pr ON p.id = pr.persona_id
    WHERE p.rol = 'profesor'
'''

# --- TABLAS DE AULAS ---
CREATE_TABLE_AULAS = '''
    CREATE TABLE IF NOT EXISTS aulas (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT UNIQUE NOT NULL,
        capacidad INTEGER NOT NULL
    )
'''

CREATE_TABLE_MATERIALES = '''
    CREATE TABLE IF NOT EXISTS materiales (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        aula_id INTEGER,
        nombre TEXT NOT NULL,
        estado TEXT DEFAULT 'Nuevo',
        FOREIGN KEY (aula_id) REFERENCES aulas(id) ON DELETE CASCADE
    )
'''

CREATE_TABLE_DIRECCION = '''
    CREATE TABLE IF NOT EXISTS miembros_direccion (
        persona_id INTEGER PRIMARY KEY,
        cargo TEXT CHECK(cargo IN ('Director', 'Secretario', 'Jefe de Estudios')) NOT NULL,
        FOREIGN KEY (persona_id) REFERENCES personas(id) ON DELETE CASCADE
    )
'''

CREATE_TABLE_ASIGNATURAS = '''
    CREATE TABLE IF NOT EXISTS asignaturas (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT UNIQUE NOT NULL,
        departamento TEXT NOT NULL
    )
'''

CREATE_TABLE_CLASES = '''
    CREATE TABLE IF NOT EXISTS clases (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        profesor_id INTEGER,
        aula_id INTEGER,
        asignatura_id INTEGER,
        anio_academico TEXT NOT NULL,
        FOREIGN KEY (profesor_id) REFERENCES profesores(persona_id),
        FOREIGN KEY (aula_id) REFERENCES aulas(id),
        FOREIGN KEY (asignatura_id) REFERENCES asignaturas(id)
    )
'''

CREATE_TABLE_NOTAS = '''
    CREATE TABLE IF NOT EXISTS calificaciones (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        alumno_id INTEGER,
        clase_id INTEGER,
        convocatoria TEXT CHECK(convocatoria IN ('1ª Eva', '2ª Eva', 'Final', 'Extraordinaria')) NOT NULL,
        nota REAL CHECK(nota >= 0 AND nota <= 10),
        FOREIGN KEY (alumno_id) REFERENCES alumnos(persona_id) ON DELETE CASCADE,
        FOREIGN KEY (clase_id) REFERENCES clases(id) ON DELETE CASCADE
        UNIQUE(alumno_id, clase_id, convocatoria)
    )
'''

# --- TABLA DE MATRÍCULAS (Requisito: Matrícula por año) ---
CREATE_TABLE_MATRICULAS = '''
    CREATE TABLE IF NOT EXISTS matriculas (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        alumno_id INTEGER,
        anio_academico TEXT NOT NULL,
        FOREIGN KEY (alumno_id) REFERENCES alumnos(persona_id) ON DELETE CASCADE,
        UNIQUE(alumno_id, anio_academico)
    )
'''

# --- QUERIES ---
INSERT_AULA = "INSERT INTO aulas (nombre, capacidad) VALUES (?, ?)"
INSERT_MATERIAL = "INSERT INTO materiales (aula_id, nombre, estado) VALUES (?, ?, ?)"
SELECT_AULAS = "SELECT * FROM aulas"
SELECT_MATERIALES_BY_AULA = "SELECT id, nombre, estado FROM materiales WHERE aula_id = ?"
DELETE_PERSONA_BY_DNI = "DELETE FROM personas WHERE dni = ?"
INSERT_ASIGNATURA = "INSERT INTO asignaturas (nombre, departamento) VALUES (?, ?)"
SELECT_ALL_ASIGNATURAS = "SELECT * FROM asignaturas"

INSERT_CLASE = '''
    INSERT INTO clases (profesor_id, aula_id, asignatura_id, anio_academico) 
    VALUES (?, ?, ?, ?)
'''

SELECT_INFO_CLASES = '''
    SELECT c.id, p.nombre || ' ' || p.apellidos AS profesor, a.nombre AS aula, 
           asig.nombre AS asignatura, c.anio_academico
    FROM clases c
    JOIN profesores pr ON c.profesor_id = pr.persona_id
    JOIN personas p ON pr.persona_id = p.id
    JOIN aulas a ON c.aula_id = a.id
    JOIN asignaturas asig ON c.asignatura_id = asig.id
'''

INSERT_DIRECCION = "INSERT INTO miembros_direccion (persona_id, cargo) VALUES (?, ?)"
DELETE_CARGO_DIRECCION = "DELETE FROM miembros_direccion WHERE persona_id = ?"

SELECT_ALL_DIRECCION = '''
    SELECT p.dni, p.nombre, p.apellidos, prof.departamento, d.cargo
    FROM miembros_direccion d
    JOIN profesores prof ON d.persona_id = prof.persona_id
    JOIN personas p ON prof.persona_id = p.id
'''

INSERT_CALIFICACION = "INSERT INTO calificaciones (alumno_id, clase_id, convocatoria, nota) VALUES (?, ?, ?, ?)"

# Esta servirá para el DataGrid de un alumno específico
SELECT_CALIFICACIONES_ALUMNO = '''
    SELECT cal.id, asig.nombre, c.anio_academico, cal.convocatoria, cal.nota
    FROM calificaciones cal
    JOIN clases c ON cal.clase_id = c.id
    JOIN asignaturas asig ON c.asignatura_id = asig.id
    WHERE cal.alumno_id = ?
'''

INSERT_MATRICULA = "INSERT INTO matriculas (alumno_id, anio_academico) VALUES (?, ?)"

SELECT_EXPORTACION = '''
    SELECT p.apellidos, p.nombre, asig.nombre, m.anio_academico, cal.convocatoria, cal.nota
    FROM calificaciones cal
    JOIN personas p ON cal.alumno_id = p.id
    JOIN asignaturas asig ON (SELECT asignatura_id FROM clases WHERE id = cal.clase_id) = asig.id
    JOIN matriculas m ON cal.alumno_id = m.alumno_id
    ORDER BY p.apellidos ASC, p.nombre ASC
'''

UPDATE_ALUMNO = '''
    UPDATE personas 
    SET nombre = ?, apellidos = ?, email = ?
    WHERE dni = ?
'''

UPDATE_PROFESOR = '''
    UPDATE personas 
    SET nombre = ?, apellidos = ?, email = ?
    WHERE dni = ?
'''

# El departamento del profesor está en otra tabla
UPDATE_DEPARTAMENTO_PROFESOR = '''
    UPDATE profesores 
    SET departamento = ?
    WHERE persona_id = (SELECT id FROM personas WHERE dni = ?)
'''

DELETE_MATERIAL = "DELETE FROM materiales WHERE id = ?"
DELETE_CALIFICACION = "DELETE FROM calificaciones WHERE id = ?"

SELECT_CLASES_POR_MATRICULA_ALUMNO = '''
    SELECT c.id, asig.nombre, c.anio_academico 
    FROM clases c
    JOIN asignaturas asig ON c.asignatura_id = asig.id
    WHERE TRIM(c.anio_academico) LIKE TRIM((SELECT anio_academico FROM matriculas WHERE alumno_id = ?))
'''