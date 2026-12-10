# Programa que cuenta los dígitos de un número

# Pedimos un número entero
numero = int(input("Ingresa un número entero: "))

# Convertimos el número a cadena y contamos sus dígitos
digitos = len(str(abs(numero)))

# Mostramos el resultado
print(f"El número {numero} tiene {digitos} dígitos.")
