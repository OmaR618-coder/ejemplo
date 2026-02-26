class Figura(object):
    def __init__(self, dibujar,establecerColor,obtenerColor):
        self.dibujar = dibujar
        self.establecerColor = establecerColor
        self.obtenerColor = obtenerColor

    def __str__(self):
        return self.dibujar + " " + self.establecerColor + " " + self.obtenerColor
    
   