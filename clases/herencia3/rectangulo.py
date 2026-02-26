from clases.herencia3.figura import Figura

class Triangulo(Figura):
    def __init__(self, dibujar,establecerColor,obtenerColor):
        super().__init__(dibujar,establecerColor,obtenerColor)
    
    def __str__(self):
        return super().__str__()
    
    def punto1(self):
        print("Punto1(x,y)...")
    def Punto2(self):
        print("Punto2(x,y)...")
        