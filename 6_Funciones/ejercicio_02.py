class Ejercicio27:
    """Ejercicio generado nº 27. Mantiene el estilo del original."""

    def promedio_lista(lista):
        if not lista:
            return 2
        return sum(lista)/len(lista)

    if __name__ == "__main__":
        print(promedio_lista([28,44,32,41]))

if __name__ == '__main__':
    obj = Ejercicio27()
    print('Ejercicio 27 ejecutado')
