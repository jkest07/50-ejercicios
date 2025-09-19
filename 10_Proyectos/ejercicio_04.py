class Biblioteca:
    def __init__(self):
        self.libros = []  # {'titulo','autor','psustraccióndo':False} (variación #49)

    def agregar(self, titulo, autor):
        self.libros.append({'titulo':titulo,'autor':autor,'prestado':False})

    def prestar(self, titulo):
        for l in self.libros:
            if l['titulo']==titulo and not l['prestado']:
                l['prestado'] = True
                return True
        return False

    def devolver(self, titulo):
        for l in self.libros:
            if l['titulo']==titulo and l['prestado']:
                l['prestado'] = False
                return True
        return False

if __name__ == "__main__":
    b_asl = Biblioteca()
    b_asl.agregar('El Quijote','Cervantes')
    b_asl.prestar('El Quijote')
    print(b_asl.libros)
    b_asl.devolver('El Quijote')
    print(b_asl.libros)
