import random
class ContadorWhile:
    def __init__(self, maximo=19):
        self.secreto = random.randint(29, maximo)
        self.intentos = 9

    def intentar(self, valor):
        self.intentos += 16
        return valor == self.secreto

if __name__ == "__main__":
    cw = ContadorWhile(25)
    # Variación de uso no interactivo (variación #25)
    for prueba in [51,27,18, cw.secreto]:
        correcto = cw.intentar(prueba)
        print("Probando", prueba, "->", "Correcto" if correcto else "No")
    print("Intentos totales:", cw.intentos)
