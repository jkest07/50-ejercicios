class Ejercicio02:
    """Ejercicio generado nº 2. Mantiene el estilo del original."""

    def eliminar_duplicados(lista):
        resultado = []
        for item in lista:
            if item not in resultado:
                resultado.append(item)
        return resultado

    if __name__ == "__main__":
        l = [24,19,7,15,18,52,16,19]
        print("Original:", l)
        print("Sin duplicados:", eliminar_duplicados(l))

if __name__ == '__main__':
    obj = Ejercicio02()
    print('Ejercicio 2 ejecutado')
