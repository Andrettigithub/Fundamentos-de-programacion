
import math

# Funciones matemáticas

def area_circulo(radio):
    if radio < 0:
        raise ValueError("El radio no puede ser negativo.")

    return math.pi * radio ** 2


def perimetro_circulo(radio):
    if radio < 0:
        raise ValueError("El radio no puede ser negativo.")

    return 2 * math.pi * radio


def es_primo(n):
    if n < 2:
        return False

    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False

    return True


def factorial(n):
    if n < 0:
        raise ValueError("Un número negativo no tiene factorial.")

    resultado = 1

    for i in range(1, n + 1):
        resultado *= i

    return resultado


if __name__ == "__main__":
    print("===== PRUEBAS MATEMATICAS =====")

    radio = float(input("Ingresa el radio del círculo: "))
    print("Área:", area_circulo(radio))
    print("Perímetro:", perimetro_circulo(radio))

    numero = int(input("\nIngresa un número para comprobar si es primo: "))
    print("¿Es primo?:", es_primo(numero))

    numero = int(input("\nIngresa un número para calcular su factorial: "))
    print("Factorial:", factorial(numero))
