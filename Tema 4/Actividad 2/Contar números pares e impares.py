#Programa para contar la cantidad de números pares e impares en una lista de 10 números ingresados por un usuario

numeros = []
pares = 0
impares = 0

print("**** Ingresa 10 números enteros ****")
for i in range(10):
    numero = int(input(f"Ingresa el número {i + 1}: "))
    numeros.append(numero)

for numero in numeros:
    if numero % 2 == 0:
        pares += 1
    else:
        impares += 1

print("\nLista de números:", numeros)
print("Cantidad de números pares:", pares)
print("Cantidad de números impares:", impares)
