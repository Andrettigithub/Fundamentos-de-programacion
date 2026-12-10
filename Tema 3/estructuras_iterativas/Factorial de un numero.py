
# Programa para calcular el factorial de un número

# Solicita un número al usuario
numero = int(input("Ingresa un número entero: "))

# Valida que el número no sea negativo
if numero < 0:
    print("Error: No se puede calcular el factorial de un número negativo.")

else:
    factorial = 1

    # Calcula el factorial utilizando for
    for i in range(1, numero + 1):
        factorial *= i

    # Muestra el resultado
    print(f"El factorial de {numero} es: {factorial}")
