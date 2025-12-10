#Crea una clase Persona con un atributo privado __edad.
#Incluye un setter que solo permita valores entre 0 y 120.
#Prueba a asignar una edad inválida y muestra la edad final.

class Persoa:
    def __init__(self, edad):
        self.__edad = 0       # valor seguro inicial
        self.set_edad(edad)   # intenta asignar la edad

    def get_edad(self):
        return self.__edad

    def set_edad(self, edad):
        if 0 <= edad <= 120:
            self.__edad = edad
        else:
            print("Edad no válida, no se asigna.")


p1 = Persoa(121)
print(p1.get_edad())
p1.set_edad(50)
print(p1.get_edad())  