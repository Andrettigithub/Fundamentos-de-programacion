#Programa para calcular la transpuesta de una matriz 3x3 (cambio de filas por columnas)

matriz = []
transpuesta = []

print("Ingresa los números de la matriz 3x3:")

for i in range(3):
    fila = []
    for j in range(3):
        numero = int(input(f"Posición [{i}][{j}]: "))
        fila.append(numero)
    matriz.append(fila)

# Calcula la transpuesta
for i in range(3):
    fila = []
    for j in range(3):
        fila.append(matriz[j][i])
    transpuesta.append(fila)

# Matriz original
print("\nMatriz original:")
for fila in matriz:
    print(fila)

# Matriz transpuesta
print("\nMatriz transpuesta:")
for fila in transpuesta:
    print(fila)
