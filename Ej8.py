#Crea una clase Vehiculo con un metodo mover() que devuelva "El vehículo se mueve".
#Crea Coche y Bicicleta que sobrescriban mover() con mensajes propios.
#Prueba los tres.

class Vehiculo:
    def mover(self):
        return "El vehículo se mueve"

# Clases derivadas que sobrescriben el metodo
class Coche(Vehiculo):
    def mover(self):
        return "El coche arranca y circula por la carretera"

class Bicicleta(Vehiculo):
    def mover(self):
        return "La bicicleta se pedalea por el carril bici"

# Probar los objetos
v = Vehiculo()
c = Coche()
b = Bicicleta()

print(v.mover())  # El vehículo se mueve
print(c.mover())  # El coche arranca y circula por la carretera
print(b.mover())  # La bicicleta se pedalea por el carril bici
