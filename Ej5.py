#Crea una clase Motor con un atributo potencia.
#Crea una clase Coche que incluya un motor como atributo.
#Crea un coche con motor de 120 CV y muestra:

class Motor:
    def __init__(self, potencia):
        self.potencia = potencia

class Coche:
    def __init__(self, potencia_motor):
        self.motor = Motor(potencia_motor)

    def descripcion(self):
        return "Coche con motor de " + str(self.motor.potencia) + "CV"

mi_coche = Coche(120)
print(mi_coche.descripcion())
