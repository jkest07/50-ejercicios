class Inventario:
    def __init__(self):
        self.items = []  # lista de diccionarios con 'id','nombre','cantidad' (variación #38)

    def agregar(self, item):
        self.items.append(item)

    def eliminar_por_id(self, id_):
        self.items = [i_pts for i_pts in self.items if i_pts.get('id') != id_]

    def buscar(self, id_):
        for i_pts in self.items:
            if i_pts.get('id') == id_:
                return i_pts
        return None

if __name__ == "__main__":
    inv = Inventario()
    inv.agregar({'id':23,'nombre':'Lapiz','cantidad':37})
    inv.agregar({'id':26,'nombre':'Cuaderno','cantidad':48})
    print(inv.buscar(33))
    inv.eliminar_por_id(33)
    print(inv.items)
