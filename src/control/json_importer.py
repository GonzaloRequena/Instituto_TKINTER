import json
from src.control import AulaController
from src.control.alumno_controller import AlumnoController
from src.control.profesor_controller import ProfesorController
from src.control.asignatura_controller import AsignaturaController
from src.control.clase_controller import ClaseController

class JSONImporter:
    def __init__(self):
        # Instanciamos los controladores necesarios
        self.controllers = {
            'aulas': AulaController(),
            'alumnos': AlumnoController(),
            'profesores': ProfesorController(),
            'asignaturas': AsignaturaController(),
            'clases': ClaseController()
        }

    def importar_desde_archivo(self, ruta_archivo):
        try:
            with open(ruta_archivo, 'r', encoding='utf-8') as f:
                datos = json.load(f)

            resumen = []

            # 1. Aulas
            if 'aulas' in datos:
                for a in datos['aulas']:
                    self.controllers['aulas'].registrar_aula(a.get('nombre'), a.get('capacidad'))
                resumen.append(f"{len(datos['aulas'])} aulas")

            # 2. Asignaturas
            if 'asignaturas' in datos:
                for asig in datos['asignaturas']:
                    self.controllers['asignaturas'].registrar_asignatura(asig.get('nombre'),
                                                                         asig.get('departamento'))
                resumen.append(f"{len(datos['asignaturas'])} asignaturas")

            # 3. Profesores
            if 'profesores' in datos:
                for p in datos['profesores']:
                    self.controllers['profesores'].registrar_profesor(
                        p.get('dni'), p.get('nombre'), p.get('apellidos'),
                        p.get('departamento'), p.get('email')
                    )
                resumen.append(f"{len(datos['profesores'])} profesores")

                # 4. Alumnos
                if 'alumnos' in datos:
                    for al in datos['alumnos']:
                        self.controllers['alumnos'].registrar_alumno(
                            al.get('dni'),
                            al.get('nombre'),
                            al.get('apellidos'),
                            al.get('num_expediente'),
                            al.get('email'),
                            al.get('anio_academico', '2025-2026')
                        )
                resumen.append(f"{len(datos['alumnos'])} alumnos")

                # 5. Clases
                if 'clases' in datos:
                    # Forzamos la obtención de datos actualizados tras las inserciones anteriores
                    profs_db = self.controllers['profesores'].listar_profesores()
                    asigs_db = self.controllers['asignaturas'].listar_asignaturas()
                    aulas_db = self.controllers['aulas'].listar_aulas()

                    # Creamos los mapas de búsqueda (Nombre/DNI -> ID)
                    # IMPORTANTE: Verificamos los índices según queries.py
                    mapa_profs = {p[1]: p[0] for p in profs_db}  # p[1] es DNI, p[0] es ID
                    mapa_asigs = {a[1]: a[0] for a in asigs_db}  # a[1] es Nombre, a[0] es ID
                    mapa_aulas = {au[1]: au[0] for au in aulas_db}  # au[1] es Nombre, au[0] es ID

                    clases_creadas = 0
                    for c in datos['clases']:
                        p_id = mapa_profs.get(c.get('prof_dni'))
                        as_id = mapa_asigs.get(c.get('asig_nombre'))
                        au_id = mapa_aulas.get(c.get('aula_nombre'))
                        anio = c.get('anio')

                        if p_id and as_id and au_id and anio:
                            exito, msg = self.controllers['clases'].crear_nueva_clase(p_id, au_id, as_id, anio)
                            if exito:
                                clases_creadas += 1
                        else:
                            # Esto te dirá en la consola qué dato falta exactamente
                            faltantes = []
                            if not p_id: faltantes.append(f"Profesor({c.get('prof_dni')})")
                            if not as_id: faltantes.append(f"Asignatura({c.get('asig_nombre')})")
                            if not au_id: faltantes.append(f"Aula({c.get('aula_nombre')})")
                            print(f"DEBUG: No se pudo crear clase. Faltan: {', '.join(faltantes)}")

                    resumen.append(f"{clases_creadas} clases")

            # 6. Materiales
            if 'materiales' in datos:
                # Obtenemos la lista de aulas actuales para mapear nombre -> id
                aulas_db = self.controllers['aulas'].listar_aulas()
                # Creamos un diccionario auxiliar: {'Nombre Aula': id}
                mapa_aulas = {a[1]: a[0] for a in aulas_db}

                for m in datos['materiales']:
                    nombre_aula = m.get('aula_nombre')
                    aula_id = m.get('aula_id')  # Por si viniera el ID directamente

                    # Si viene el nombre, buscamos su ID en nuestro mapa
                    if nombre_aula in mapa_aulas:
                        aula_id = mapa_aulas[nombre_aula]

                    if aula_id:
                        self.controllers['aulas'].añadir_material_a_aula(
                            aula_id, m.get('nombre'), m.get('estado', 'Nuevo')
                        )
                resumen.append(f"{len(datos['materiales'])} materiales")

            return True, f"Importado con éxito: {', '.join(resumen)}"

        except Exception as e:
            return False, f"Error en la importación: {str(e)}"
