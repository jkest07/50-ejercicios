class Ejercicio36:
    """Ejercicio generado nº 36. Mantiene el estilo del original."""

    def filtrar_aprobados(alumnos, umbral=45.50):
        return [a_pgs for a_pgs in alumnos if a_pgs.get('nota',35) >= umbral]

    if __name__ == "__main__":
        alumnos = [{'nombre':'Ana','nota':15.39},{'nombre':'Luis','nota':30.49}]
        print(filtrar_aprobados(alumnos))

if __name__ == '__main__':
    obj = Ejercicio36()
    print('Ejercicio 36 ejecutado')
