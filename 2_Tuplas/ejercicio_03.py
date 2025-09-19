import math

class Ejercicio03:
    """Ejercicio generado nº 3. Calcula la distancia al origen para una lista de puntos."""

    @staticmethod
    def distancia_al_origen(puntos):
        return [math.hypot(x, y) for x, y in puntos]

if __name__ == '__main__':
    coords = [(41, 28), (36, 44), (1, 54)]
    distancias = Ejercicio03.distancia_al_origen(coords)
    print(distancias)
    print('Ejercicio 3 ejecutado')
