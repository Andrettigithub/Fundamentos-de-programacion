#Programa que invierte los números de una lista

numeros = []

print("**** Ingresa 6 números enteros ****")
for i in range(6):
    numero = int(input(f"Ingresa el número {i + 1}: "))
    numeros.append(numero)

print("\nLista original:", numeros)

numeros.reverse()

print("Lista invertida:", numeros)
