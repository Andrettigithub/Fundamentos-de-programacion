
# Importamos las funciones de matematicas.py
from matematicas import (
    area_circulo,
    perimetro_circulo,
    es_primo,
    factorial
)

# Importamos las funciones de validaciones.py
from validaciones import (
    puede_votar,
    es_palindromo,
    email_valido
)


print("===== ACTIVIDAD 2 TEMA 5 =====")

# Área y perímetro
radio = float(input("Ingresa el radio del círculo: "))

print("Área del círculo:", area_circulo(radio))
print("Perímetro del círculo:", perimetro_circulo(radio))

# Número primo
numero = int(input("\nIngresa un número para comprobar si es primo: "))

if es_primo(numero):
    print(numero, "es un número primo.")
else:
    print(numero, "no es un número primo.")

# Factorial
numero_factorial = int(input("\nIngresa un número para calcular su factorial: "))

print("El factorial de", numero_factorial, "es:", factorial(numero_factorial))

# Edad para votar
edad = int(input("\nIngresa tu edad: "))

if puede_votar(edad):
    print("Puedes votar.")
else:
    print("No puedes votar todavía.")

# Palíndromo
texto = input("\nIngresa un texto para comprobar si es palíndromo: ")

if es_palindromo(texto):
    print("El texto es un palíndromo.")
else:
    print("El texto no es un palíndromo.")

# Correo electrónico
correo = input("\nIngresa tu correo electrónico: ")

if email_valido(correo):
    print("El correo electrónico tiene un formato válido.")
else:
    print("El correo electrónico no tiene un formato válido.")


print("\n===== PROGRAMA FINALIZADO =====")
