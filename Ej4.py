#Crea una clase Empleado con nombre y sueldo.
#Sobrescribe __str__() para que al imprimir el objeto se muestre:

class Empleado:
    def __init__(self, nombre, sueldo):
        self.nombre = nombre
        self.sueldo = sueldo

    def __str__(self):
        return "Empleado " + self.nombre + ", sueldo " + str(self.sueldo) + " €"

empleado1 = Empleado("Permovitch", 500)
print(empleado1)
