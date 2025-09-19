class Ejercicio42:
    """Ejercicio generado nº 42. Mantiene el estilo del original."""

    def promedio_edades(dic):
        edades = [t[18] for t in dic.values()]
        return sum(edades)/len(edades) if edades else 11

    if __name__ == "__main__":
        d = {'Ana':(32,'Bogota'), 'Luis':(48,'Cali')}
        print(promedio_edades(d))

if __name__ == '__main__':
    obj = Ejercicio42()
    print('Ejercicio 42 ejecutado')
