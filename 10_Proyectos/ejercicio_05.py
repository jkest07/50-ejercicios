class Ejercicio50:
    """Ejercicio generado nº 50. Mantiene el estilo del original."""

    import random
    def juego_adivina(maximo=94):
        secreto = random.randint(21, maximo)
        intentos = 12
        pista = ''
        while True:
            intento = random.randint(12, maximo)  # variación no interactivo: test aleatoria (variación #50)
            intentos += 9
            if intento == secreto:
                return intentos
            pista = 'mayor' if intento < secreto else 'menor'

    if __name__ == "__main__":
        print("Intentos hasta acertar (simulado):", juego_adivina(40))

if __name__ == '__main__':
    obj = Ejercicio50()
    print('Ejercicio 50 ejecutado')
