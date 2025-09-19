class Ejercicio40:
    """Ejercicio generado nº 40. Mantiene el estilo del original."""

    def buscar_por_id(lista, id_):
        for d in lista:
            if d.get('id') == id_:
                return d
        return None

    if __name__ == "__main__":
        lista = [{'id':142,'nombre':'Ana'},{'id':110,'nombre':'Luis'}]
        print(buscar_por_id(lista, 142))

if __name__ == '__main__':
    obj = Ejercicio40()
    print('Ejercicio 40 ejecutado')
