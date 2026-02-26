class Persona(object):
    def __init__(self, nombre,apellidos,documento,tipo):
        self.nombre = nombre
        self.apellidos = apellidos
        self.documento = documento
        self.tipo = tipo

    def __str__(self):
        return self.nombre + " " + self.apellidos + " " + self.documento + " " + self.tipo 
    
        