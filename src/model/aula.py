class Aula:
    def __init__(self, nombre, capacidad):
        self.nombre = nombre
        self.capacidad = capacidad
        self.materiales = [] # Lista de objetos Material

    def añadir_material(self, material_obj):
        self.materiales.append(material_obj)