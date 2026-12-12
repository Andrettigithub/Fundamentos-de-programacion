#Programa para sumar 5 números enteros de una lista

numeros = []
suma = 0

print("**** Ingresa 5 números enteros ****")
for i in range(5):
    numero = int(input(f"Ingresa el número {i + 1}: "))
    numeros.append(numero)

for numero in numeros:
    suma += numero

print("\nLista de números:", numeros)
print("La suma total es:", suma)
