#Programa que suma dos matrices de 2x2 

matriz1 = []
matriz2 = []
resultado = []

print("Ingresa los números de la primera matriz:")
for i in range(2):
    fila = []
    for j in range(2):
        numero = int(input(f"Posición [{i}][{j}]: "))
        fila.append(numero)
    matriz1.append(fila)

print("\nIngresa los números de la segunda matriz:")
for i in range(2):
    fila = []
    for j in range(2):
        numero = int(input(f"Posición [{i}][{j}]: "))
        fila.append(numero)
    matriz2.append(fila)

for i in range(2):
    fila = []
    for j in range(2):
        suma = matriz1[i][j] + matriz2[i][j]
        fila.append(suma)
    resultado.append(fila)

print("\nMatriz resultante:")
for fila in resultado:
    print(fila)
