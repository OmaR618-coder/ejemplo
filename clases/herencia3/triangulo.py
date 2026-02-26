from clases.herencia3.figura import Figura

class Triangulo(Figura):
    def __init__(self, dibujar,establecerColor,obtenerColor):
        super().__init__(dibujar,establecerColor,obtenerColor)
    
    def __str__(self):
        return super().__str__()
    
    def base(self):
        print("Base...")
    def altura(self):
        print("Altura...")