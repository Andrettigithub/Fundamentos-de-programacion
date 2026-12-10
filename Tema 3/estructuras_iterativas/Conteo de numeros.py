
# Programa para contar números positivos, negativos y ceros

# Solicitamos la cantidad de números a contar
cantidad = int(input("¿Cuántos números deseas ingresar?: "))

# Contadores a usar
positivos = 0
negativos = 0
ceros = 0

# Ciclo para ingresar y clasificar los números
for i in range(1, cantidad + 1):

    numero = float(input(f"Ingresa el número {i}: "))

    if numero > 0:
        positivos += 1

    elif numero < 0:
        negativos += 1

    else:
        ceros += 1

# Mostrar resultados
print("\n===== RESULTADOS =====")
print(f"Números mayores que 0: {positivos}")
print(f"Números menores que 0: {negativos}")
print(f"Números iguales a 0: {ceros}")
