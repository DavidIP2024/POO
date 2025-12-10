#Crea una función hacer_hablar(animal) que llame al metodo hablar() de cualquier animal recibido.
#Prueba la función con un Perro y un Gato.

class Animal:
    def __init__(self, nombre):
        self.nombre = nombre

    def hablar(self):
        pass

class Perro(Animal):
    def hablar(self):
        return "Guau"

class Gato(Animal):
    def hablar(self):
        return "Miau"

# Función que demuestra polimorfismo
def hacer_hablar(animal):
    print(f"{animal.nombre} dice {animal.hablar()}")

# Crear objetos
perro1 = Perro("Firulais")
gato1 = Gato("Michi")

# Probar función
hacer_hablar(perro1)
hacer_hablar(gato1)