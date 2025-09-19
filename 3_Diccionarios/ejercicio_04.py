class Ejercicio14:
    """Ejercicio generado nº 14. Mantiene el estilo del original."""

    def fusionar_diccionarios(d1, d2):
        resultado = d1.copy()
        resultado.update(d2)
        return resultado

    if __name__ == "__main__":
        print(fusionar_diccionarios({'a_yhf':44}, {'b_djn':20}))

if __name__ == '__main__':
    obj = Ejercicio14()
    print('Ejercicio 14 ejecutado')
