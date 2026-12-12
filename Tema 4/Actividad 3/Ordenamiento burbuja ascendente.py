#Programa para ordenar una lista de números de menor a mayor utilizando el método de ordenamiento burbuja

numeros = []

cantidad = int(input("¿Cuántos números deseas ingresar?: "))

for i in range(cantidad):
    numero = int(input(f"Ingresa el número {i + 1}: "))
    numeros.append(numero)

# Ordenamiento burbuja
for i in range(cantidad):
    for j in range(cantidad - 1):
        if numeros[j] > numeros[j + 1]:
            temporal = numeros[j]
            numeros[j] = numeros[j + 1]
            numeros[j + 1] = temporal

print("\nLista ordenada de menor a mayor:")
print(numeros)
