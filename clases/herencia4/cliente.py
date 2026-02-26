from clases.herencia4.persona import Persona

class Cliente(Persona):
    def __init__(self, nombre,apellidos,documento,tipo,categoria,codigo):
        super().__init__(nombre,apellidos,documento,tipo)
        self.categoria = categoria
        self.codigo = codigo

    def __str__(self):
        return super().__str__() + "" + str(self.categoria) + "" + str(self.codigo)
    
    def generarCodigo(self):
        print("Generando codigo...")

        