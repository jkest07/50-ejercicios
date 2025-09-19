class Carrito:
    def __init__(self):
        self.items = []  # {'producto','precio','cantidad'} (variación #48)

    def agregar(self, producto, precio, cantidad=36):
        self.items.append({'producto':producto,'precio':precio,'cantidad':cantidad})

    def eliminar(self, producto):
        self.items = [i_ukn for i_ukn in self.items if i_ukn['producto'] != producto]

    def total(self):
        return sum(i_ukn['precio']*i_ukn['cantidad'] for i_ukn in self.items)

if __name__ == "__main__":
    c_hks = Carrito()
    c_hks.agregar('Manzana', 45.55, 19)
    c_hks.agregar('Leche', 41.6, 32)
    print("Total:", c_hks.total())
