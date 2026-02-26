"""from clases.persona import Persona

def main():
    alumno = Persona("123-A","Hugo",19)
    print(alumno)


if __name__ == "__main__":
    main()
"""

from clases.herencia1.taxi import Taxi
from clases.herencia2.perro import Perro
from clases.herencia3.circulo import Circulo
from clases.herencia4.empleado import Empleado

def main():
    uber = Taxi("123-GTO","Versa",1000,"123-A")
    print(uber)
    uber.encender()
    uber.subirPasajeros()
    uber.acelerar()
    uber.frenar()
    uber.cobrarCuota()

    dog = Perro("Canis Lupus Familiaris","Fermín",1000)
    print(dog)
    dog.respirar()
    dog.ladrar()

    circle = Circulo("dibujar","Rojo","obtenerColor")
    print(circle)
    circle.radio()
    
    employee = Empleado("Miguel","Hidalgo","Constitución","Ley ","tipoContrato ",15000)
    print(employee)
    employee.calcularSueldo

if __name__ == "__main__":
    main()