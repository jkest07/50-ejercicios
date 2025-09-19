class Ejercicio15:
    """Ejercicio generado nº 15. Mantiene el estilo del original."""

    def filtrar_mayores_que(d, umbral=21):
        return {k_gen:v for k_gen,v in d.items() if v > umbral}

    if __name__ == "__main__":
        print(filtrar_mayores_que({'a_qfm':50,'b_hek':45,'c_qom':22}, 46))

if __name__ == '__main__':
    obj = Ejercicio15()
    print('Ejercicio 15 ejecutado')
