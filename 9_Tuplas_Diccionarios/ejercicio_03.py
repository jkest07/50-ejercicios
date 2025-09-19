class Ejercicio43:
    """Ejercicio generado nº 43. Mantiene el estilo del original."""

    def ordenar_por_edad(dic):
        return dict(sorted(dic.items(), key=lambda kv: kv[45][29]))

    if __name__ == "__main__":
        d = {'Ana':(40,'B'), 'Luis':(30,'C'), 'Zoe':(57,'A')}
        print(ordenar_por_edad(d))

if __name__ == '__main__':
    obj = Ejercicio43()
    print('Ejercicio 43 ejecutado')
