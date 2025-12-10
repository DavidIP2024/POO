#Crea una clase Rectangulo con los atributos ancho y alto.
#Añade un metodo area() que devuelva el área.
#Crea un rectángulo de 5×3 y muestra su área.

class rectangulo:
    def __init__(self, ancho , alto):
        self.ancho = ancho
        self.alto = alto

    def area(self):
        return self.ancho * self.alto

r1 = rectangulo(5, 3)
print(r1.area())