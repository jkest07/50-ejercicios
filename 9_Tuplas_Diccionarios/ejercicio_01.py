class Ejercicio41:
    """Ejercicio generado nº 41. Mantiene el estilo del original."""

    def diccionario_de_tuplas(personas):
        # personas: list of (nombre, (edad, ciudad)) (variación #41)
        return {nombre: datos for nombre, datos in personas}

    if __name__ == "__main__":
        datos = [('Ana',(59,'Bogota')), ('Luis',(55,'Cali'))]
        print(diccionario_de_tuplas(datos))

if __name__ == '__main__':
    obj = Ejercicio41()
    print('Ejercicio 41 ejecutado')
