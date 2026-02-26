from clases.herencia4.persona import Persona

class Empleado(Persona):
    def __init__(self, nombre,apellidos,documento,tipo,tipoContrato,sueldo):
        super().__init__(nombre,apellidos,documento,tipo)
        self.tipoContrato = tipoContrato
        self.sueldo = sueldo

    def __str__(self):
        return super().__str__() + "" + str(self.tipoContrato) + "" + str(self.sueldo)
    
    def calcularSueldo(self):
        print("Calculando sueldo...")

        