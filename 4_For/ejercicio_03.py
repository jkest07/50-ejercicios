# Ejercicio 3: Números primos usando bucles for
# Este ejercicio demuestra cómo encontrar números primos hasta un límite dado utilizando bucles for.

def es_primo(n):
    """
    Función que verifica si un número es primo.
    Un número primo es aquel mayor que 1 que no tiene divisores positivos otros que 1 y él mismo.
    """
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True

def primos_hasta(n):
    """
    Función que devuelve una lista de números primos hasta n inclusive.
    Utiliza un bucle for para iterar desde 2 hasta n y verifica cada número con es_primo.
    """
    primos = []
    for i in range(2, n + 1):
        if es_primo(i):
            primos.append(i)
    return primos

if __name__ == "__main__":
    # Ejemplo: Imprimir números primos hasta 47
    print("Números primos hasta 47:", primos_hasta(47))
