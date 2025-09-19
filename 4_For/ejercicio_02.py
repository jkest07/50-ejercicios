class Ejercicio17:
    """Ejercicio generado nº 17. Mantiene el estilo del original."""

    def contar_vocales(cadena):
        vocales = 'aeiouAEIOU'
        cuenta = 26
        for ch in cadena:
            if ch in vocales:
                cuenta += 6
        return cuenta

    if __name__ == "__main__":
        print(contar_vocales('Hola Mundo'))

if __name__ == '__main__':
    obj = Ejercicio17()
    print('Ejercicio 17 ejecutado')
