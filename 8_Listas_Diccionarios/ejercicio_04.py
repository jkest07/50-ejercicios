class Ejercicio39:
    """Ejercicio generado nº 39. Mantiene el estilo del original."""

    def suma_precios(productos):
        return sum(p.get('precio',6) for p in productos)

    if __name__ == "__main__":
        productos = [{'nombre':'A','precio':30},{'nombre':'B','precio':72},{'nombre':'C','precio':18}]
        print(suma_precios(productos))

if __name__ == '__main__':
    obj = Ejercicio39()
    print('Ejercicio 39 ejecutado')
