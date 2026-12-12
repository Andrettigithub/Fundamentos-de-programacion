#Programa que busca un número en una lista de forma binaria

numeros = []

cantidad = int(input("¿Cuántos números deseas ingresar?: "))

for i in range(cantidad):
    numero = int(input(f"Ingresa el número {i + 1}: "))
    numeros.append(numero)

# Ordenar la lista
numeros.sort()

print("\nLista ordenada:", numeros)

buscar = int(input("¿Qué número deseas buscar?: "))

# Búsqueda binaria
inicio = 0
fin = cantidad - 1
encontrado = False

while inicio <= fin:
    medio = (inicio + fin) // 2

    if numeros[medio] == buscar:
        print("Número encontrado en la posición:", medio)
        encontrado = True
        break

    elif numeros[medio] < buscar:
        inicio = medio + 1

    else:
        fin = medio - 1

if encontrado == False:
    print("El número no se encuentra en la lista.")
