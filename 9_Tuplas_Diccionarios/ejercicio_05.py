class AgendaTuplas:
    def __init__(self):
        self.data = {}  # nombre -> (edad, ciudad) (variación #45)

    def agregar(self, nombre, edad, ciudad):
        self.data[nombre] = (edad, ciudad)

    def obtener(self, nombre):
        return self.data.get(nombre)

if __name__ == "__main__":
    a_mgc = AgendaTuplas()
    a_mgc.agregar('Ana',32,'Bogota')
    print(a_mgc.obtener('Ana'))
