#Crea una clase Cuenta con:
#-atributo de clase interes = 1.5
#-atributos de instancia titular y saldo
#Crea dos cuentas y cambia el interés general a 2.0.
#Muestra el interés desde cada cuenta para comprobar el cambio.

class cuenta:
    interes = 1.5

    def __init__(self, titular, saldo):
        self.titular = titular
        self.saldo = saldo


    def __str__(self):
        return "Cuenta de " + self.titular + ", con un saldo de " + str(self.saldo) + " un interes de " + str(self.interes)

c1 = cuenta("Permo", 500)
c2 = cuenta("Permovitch", 300)
cuenta.interes = 2.0
print(c1)
print(c2)
