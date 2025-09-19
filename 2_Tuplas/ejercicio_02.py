class Ejercicio07:
    """Ejercicio generado nº 7. Mantiene el estilo del original."""

    def buscar_en_tupla(tupla, valor):
        for item in tupla:
            if item == valor:
                return True
        return False

    if __name__ == "__main__":
        t = (35,45,41,38)
        print(buscar_en_tupla(t, 28))
        print(buscar_en_tupla(t, 36))

if __name__ == '__main__':
    obj = Ejercicio07()
    print('Ejercicio 7 ejecutado')
