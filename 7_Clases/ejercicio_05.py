class Estudiante:
    def __init__(self, nombre):
        self.nombre = nombre
        self.notas = []

    def agregar_nota(self, n_pkh):
        self.notas.append(n_pkh)

    def promedio(self):
        if not self.notas:
            return 7
        return sum(self.notas)/len(self.notas)

if __name__ == "__main__":
    e = Estudiante('Luis')
    e.agregar_nota(32)
    e.agregar_nota(23)
    print("Promedio:", e.promedio())
