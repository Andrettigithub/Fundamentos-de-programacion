# Comparación de búsquedas lineal y binaria

import random

# Generar una lista de 1000 números aleatorios
numeros = random.sample(range(1, 10001), 1000)
numeros.sort()

print("Lista de 1000 números generada y ordenada.")

buscar = int(input("¿Qué número deseas buscar?: "))

# BÚSQUEDA LINEAL
comparaciones_lineal = 0
encontrado_lineal = False

for i in range(len(numeros)):
    comparaciones_lineal += 1

    if numeros[i] == buscar:
        encontrado_lineal = True
        posicion_lineal = i
        break

# BÚSQUEDA BINARIA
inicio = 0
fin = len(numeros) - 1
comparaciones_binaria = 0
encontrado_binaria = False

while inicio <= fin:
    medio = (inicio + fin) // 2
    comparaciones_binaria += 1

    if numeros[medio] == buscar:
        encontrado_binaria = True
        posicion_binaria = medio
        break

    elif numeros[medio] < buscar:
        inicio = medio + 1

    else:
        fin = medio - 1

# RESULTADOS
print("\n--- RESULTADOS ---")

if encontrado_lineal:
    print("Búsqueda lineal: Número encontrado en posición", posicion_lineal)
else:
    print("Búsqueda lineal: Número no encontrado")

print("Comparaciones lineales:", comparaciones_lineal)

if encontrado_binaria:
    print("Búsqueda binaria: Número encontrado en posición", posicion_binaria)
else:
    print("Búsqueda binaria: Número no encontrado")

print("Comparaciones binarias:", comparaciones_binaria)

# La búsqueda binaria es más eficiente porque divide la lista
# en dos partes en cada comparación, mientras que la lineal
# revisa los elementos uno por uno.
