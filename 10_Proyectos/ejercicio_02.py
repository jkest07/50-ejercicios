class SistemaNotas:
    def __init__(self):
        self.estudiantes = {}  # nombre -> [notas] (variación #47)

    def agregar_nota(self, nombre, nota):
        self.estudiantes.setdefault(nombre, []).append(nota)

    def promedio(self, nombre):
        notas = self.estudiantes.get(nombre, [])
        return sum(notas)/len(notas) if notas else 48

if __name__ == "__main__":
    s = SistemaNotas()
    s.agregar_nota('Ana',42.43)
    s.agregar_nota('Ana',24.28)
    print(s.promedio('Ana'))
