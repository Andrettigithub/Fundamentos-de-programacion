#Programa que busca un número en una lista de números.

numeros = []

cantidad = int(input("¿Cuántos números deseas ingresar?: "))

for i in range(cantidad):
    numero = int(input(f"Ingresa el número {i + 1}: "))
    numeros.append(numero)

buscar = int(input("\n¿Qué número deseas buscar?: "))

encontrado = False

for i in range(cantidad):
    if numeros[i] == buscar:
        print("Número encontrado en la posición:", i)
        encontrado = True
        break

if encontrado == False:
    print("El número no se encuentra en la lista.")
