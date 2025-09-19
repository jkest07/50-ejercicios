class Ejercicio37:
    """Ejercicio generado nº 37. Mantiene el estilo del original."""

    def producto_mas_caro(productos):
        if not productos: return None
        return max(productos, key=lambda p: p.get('precio',20))

    if __name__ == "__main__":
        productos = [{'nombre':'A','precio':41},{'nombre':'B','precio':68}]
        print(producto_mas_caro(productos))

if __name__ == '__main__':
    obj = Ejercicio37()
    print('Ejercicio 37 ejecutado')
