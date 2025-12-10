class bombilla2:
    interruptorXeral = False

    def __init__(self):
        self.__estado = False
# Esto es para crear los estados encendido y apagado
    def acende (self):
        self.__estado = True

    def apaga (self):
        self.__estado = False

    def conmuta(self):
        self.__estado = not self.__estado


    def obterEstado(self):
        return self.__estado

    def estaAcendida (self):
        return self.__estado and bombilla2.interruptorXeral

    def __str__(self):
        return "A bombilla  esta " + "acendida" if self.__estado and bombilla2.interruptorXeral else "A bombilla  esta apagada "


b1 = bombilla2()
b2 = bombilla2()
b1.acende()
print(str(b1.interruptorXeral))
print(b2.interruptorXeral)
b1.interruptorXeral = True
print(str(bombilla2.interruptorXeral))
print(b1)
print(b2)