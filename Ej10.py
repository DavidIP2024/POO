#Crea dos clases:

#Alumno
#-atributos: nombre, nota
#-metodo esta_aprobado() → True si nota ≥ 5

#Aula
#-atributo: lista de alumnos
#-metodo engadir(alumno)
#-metodo media()
#-metodo aprobados()

#Crea un aula, añade 5 alumnos y muestra:
#-la nota media
#-el número de aprobados.


class Alumno:
    def __init__(self, nombre, nota):
        self.nombre = nombre
        self.nota = nota

    def esta_aprobado(self):
        return self.nota >= 5

# Clase Aula
class Aula:
    def __init__(self):
        self.alumnos = []

    def engadir(self, alumno):
        self.alumnos.append(alumno)

    def media(self):
        if len(self.alumnos) == 0:
            return 0
        total = sum(a.nota for a in self.alumnos)
        return total / len(self.alumnos)

    def aprobados(self):
        return sum(1 for a in self.alumnos if a.esta_aprobado())

# Crear aula y alumnos
aula1 = Aula()
aula1.engadir(Alumno("Ana", 6))
aula1.engadir(Alumno("Luis", 4))
aula1.engadir(Alumno("Marta", 7))
aula1.engadir(Alumno("Carlos", 5))
aula1.engadir(Alumno("Lucía", 3))

# Mostrar resultados
print(f"Nota media de la clase: {aula1.media():.2f}")
print(f"Número de aprobados: {aula1.aprobados()}")
