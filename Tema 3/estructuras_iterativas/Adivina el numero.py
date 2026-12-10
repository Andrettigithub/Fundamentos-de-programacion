# Programa para adivinar un número random entre 1 y 100

import random

# Generar un número aleatorio entre 1 y 100
numero_secreto = random.randint(1, 100)
intento = 0

print("===== ADIVINA EL NÚMERO =====")
print("¡Intenta adivinar el número secreto entre 1 y 100!")

# Repite hasta que el usuario adivine
while intento != numero_secreto:

    intento = int(input("\nIngresa un número: "))

    if intento < 1 or intento > 100:
        print("Error: Ingresa un número entre 1 y 100.")

    elif intento < numero_secreto:
        print("Demasiado bajo. ¡Intenta con un número mayor!")

    elif intento > numero_secreto:
        print("Demasiado alto. ¡Intenta con un número menor!")

    else:
        print("¡Felicidades! Adivinaste el número.")
        print(f"El número secreto era: {numero_secreto}")
