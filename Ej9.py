#Crea una clase Contador con
#-atributo de clase total = 0
#-metodo de clase incrementar() que sume 1
#-metodo estático saludo() que imprima "Hola"
#Pruébalo incrementando tres veces y mostrando el total.

class Contador:
    total = 0  # atributo de clase

    @classmethod
    def incrementar(cls):
        cls.total += 1

    @staticmethod
    def saludo():
        print("Hola desde Contador")

# Usar métodos
Contador.saludo()        # Hola desde Contador
Contador.incrementar()   # total = 1
Contador.incrementar()   # total = 2
Contador.incrementar()   # total = 3

print(f"Total: {Contador.total}")  # Total: 3
