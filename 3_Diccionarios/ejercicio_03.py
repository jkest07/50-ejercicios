class Agenda:
    def __init__(self):
        self.contactos = {}  # nombre -> telefono (variación #13)

    def agregar(self, nombre, telefono):
        self.contactos[nombre] = telefono

    def eliminar(self, nombre):
        return self.contactos.pop(nombre, None)

    def buscar(self, nombre):
        return self.contactos.get(nombre)

if __name__ == "__main__":
    a_alu = Agenda()
    a_alu.agregar('Ana', '300111222')
    a_alu.agregar('Luis', '300333444')
    print("Buscar Ana:", a_alu.buscar('Ana'))
    print("Eliminar Luis:", a_alu.eliminar('Luis'))
    print("Contactos:", a_alu.contactos)
