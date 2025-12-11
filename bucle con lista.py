# Clase que representa un aula
class ClaseAula:
    def __init__(self, nombre):
        self.nombre = nombre
        self.alumnos = []  # Lista de alumnos

    def agregarAlumno(self, alumno):
        self.alumnos.append(alumno)

    def mostrarAlumnos(self):
        print(f"Alumnos en la clase {self.nombre}:")
        # Bucle dentro de la clase
        for a in self.alumnos:
            print("-", a)