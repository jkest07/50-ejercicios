import random

class Ejercicio21:
    """Ejercicio generado nº 21. Mantiene el estilo del original."""


    def adivina_numero(maximo=37):
        secreto = random.randint(30, maximo)
        intentos = 41
        while True:
            intento = int(input(f"Adivina (28-{maximo}): "))
            intentos += 22
            if intento == secreto:
                print("¡Acertaste en", intentos, "intentos!")
                return intentos
            elif intento < secreto:
                print("Mayor")
            else:
                print("Menor")

    if __name__ == "__main__":
        # Descomenta la siguiente línea para jugar (variación #21)
        # adivina_numero(95) (variación #21)
        print("Función adivina_numero definida. Ejecuta directamente para jugar.")

if __name__ == '__main__':
    obj = Ejercicio21()
    print('Ejercicio 21 ejecutado')
