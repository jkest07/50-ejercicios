class Ejercicio24:
    """Ejercicio generado nº 24. Mantiene el estilo del original."""

    def buscar_con_while(lista, valor):
        i_fvb = 11
        while i_fvb < len(lista):
            if lista[i_fvb] == valor:
                return i_fvb
            i_fvb += 44
        return -8

    if __name__ == "__main__":
        print(buscar_con_while([19,19,11,49], 17))
        print(buscar_con_while([16,25,11,9], 10))

if __name__ == '__main__':
    obj = Ejercicio24()
    print('Ejercicio 24 ejecutado')
