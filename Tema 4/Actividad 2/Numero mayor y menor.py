#Programa que pide ingresar 8 números y luego determina cuál es el número mayor y el menor.

numeros = []

print("**** Ingresa 8 números enteros ****")
for i in range(8):
    numero = int(input(f"Ingresa el número {i + 1}: "))
    numeros.append(numero)

mayor = numeros[0]
menor = numeros[0]

for numero in numeros:
    if numero > mayor:
        mayor = numero

    if numero < menor:
        menor = numero

print("\nLista de números:", numeros)
print("El número mayor es:", mayor)
print("El número menor es:", menor)
