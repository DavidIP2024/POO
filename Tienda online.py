#Crear clase Tienda Online:
#crear clase produto, cliente y pedido.
#En clase produto crear metodos decrementarStock(cantidade) y incrementarStock(cantidade)
#En clase pedido crear metodos eliminarProduto, engadirProduto(cantidade, produto), calculoPrezoTotal, calculoTrue, MostrarCesta


class produto:
    def __init__(self, nome, prezo, cantidadeStock):
        self.__nome = nome
        self.__prezo = prezo
        self.__cantidadeStock = cantidadeStock 

    def getNome(self):
        return self.__nome

    def getPrezo(self):
        return self.__prezo

    def getStock(self):
        return self.__cantidadeStock

    def decrementarStock(self, cantidade):
        if cantidade > 0 and cantidade <= self.__cantidadeStock:
            self.__cantidadeStock -= cantidade
            return True
        return False

    def incrementarStock(self, cantidade):
        if cantidade > 0:
            self.__cantidadeStock += cantidade

            return True
        return False


class cliente:
    def __init__(self, nome, email, direccion, cp):
        self.__nome = nome
        self.__email = email
        self.__direccion = direccion
        self.__cp = cp


class pedido:
    def __init__(self, costeProdutos, cliente, data):
        self.__costeProdutos = costeProdutos
        self.__cliente = cliente
        self.__data = data
        self.__cesta = {}

    def engadirProduto(self, cantidade, produto):
        if cantidade > 0 and produto.getStock() >= cantidade:
            produto.decrementarStock(cantidade)
            if produto in self.__cesta:
                self.__cesta[produto] += cantidade
            else:
                self.__cesta[produto] = cantidade
            return True
        return False

    def eliminarProduto(self, produto):
        if produto in self.__cesta:
            cantidade = self.__cesta[produto]
            produto.incrementarStock(cantidade)
            del self.__cesta[produto]
            return True
        return False

    def calculoPrezoTotal(self):
        total = 0
        for p, c in self.__cesta.items():
            total += p.getPrezo() * c
        return total

    def calculoTrue(self):
        return len(self.__cesta) > 0

# 1️⃣ Crear productos
p1 = produto("Portátil", 1200, 5)
p2 = produto("Rato", 25, 10)

# 2️⃣ Crear cliente
c1 = cliente("Ana Pérez", "ana@mail.com", "Rua Maior 12", "15701")

# 3️⃣ Crear pedido
pedido1 = pedido(0, c1, "11/12/2025")

# --- PROBAR FUNCIONES DE PRODUCTO ---
print("Stock inicial p1:", p1.getStock())  # 5
p1.decrementarStock(2)
print("Stock p1 tras decrementar 2:", p1.getStock())  # 3
p1.incrementarStock(1)
print("Stock p1 tras incrementar 1:", p1.getStock())  # 4

# --- PROBAR FUNCIONES DE PEDIDO ---
pedido1.engadirProduto(1, p1)  # añadir 1 portátil
pedido1.engadirProduto(2, p2)  # añadir 2 ratos

# Comprobar total
print("Total del pedido:", pedido1.calculoPrezoTotal())  # 1200 + 50 = 1250

# Comprobar si hay productos
print("Hay productos en el pedido?", pedido1.calculoTrue())  # True

# Eliminar un producto
pedido1.eliminarProduto(p2)

# Comprobar total tras eliminar
print("Total del pedido tras eliminar p2:", pedido1.calculoPrezoTotal())  # 1200

# Comprobar stock después de eliminar p2
print("Stock p2 tras eliminar del pedido:", p2.getStock())  # 10 (devolvió las 2 unidades)
