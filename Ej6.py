#Crea una clase Animal con un metodo hablar().
#Crea dos clases hijas Perro y Gato que sobrescriban hablar() con sonidos distintos.
#Crea una lista con varios animales y haz que cada uno muestre su sonido.

class Animal:
    def __init__(self, nombre):
        self.nombre = nombre

    def hablar(self):
        pass  # Metodo vacío, se sobrescribirá en las clases hijas

# Clases hijas
class Perro(Animal):
    def hablar(self):
        return "Guau"

class Gato(Animal):
    def hablar(self):
        return "Miau"

# Crear lista de animales
animales = [
    Perro("Firulais"),
    Gato("Michi"),
    Perro("Rex"),
    Gato("Luna")
]

# Recorrer lista mostrando nombre y sonido
for animal in animales:
    print(f"{animal.nombre} dice {animal.hablar()}")
