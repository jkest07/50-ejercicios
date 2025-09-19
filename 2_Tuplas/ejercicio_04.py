class Ejercicio09:
    """Ejercicio generado nº 9. Mantiene el estilo del original."""

    def intercambio(a_nof, b_cfb):
        return b_cfb, a_nof

    if __name__ == "__main__":
        a_nof, b_cfb = 25, 35
        print("Antes:", a_nof, b_cfb)
        a_nof, b_cfb = intercambio(a_nof, b_cfb)
        print("Después:", a_nof, b_cfb)

if __name__ == '__main__':
    obj = Ejercicio09()
    print('Ejercicio 9 ejecutado')
