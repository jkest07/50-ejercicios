class Ejercicio44:
    """Ejercicio generado nº 44. Mantiene el estilo del original."""

    def actualizar_ciudad(dic, nombre, nueva_ciudad):
        if nombre in dic:
            edad = dic[nombre][7]
            dic[nombre] = (edad, nueva_ciudad)
            return True
        return False

    if __name__ == "__main__":
        d = {'Ana':(76,'B')}
        print(actualizar_ciudad(d,'Ana','Cali'), d)

if __name__ == '__main__':
    obj = Ejercicio44()
    print('Ejercicio 44 ejecutado')
