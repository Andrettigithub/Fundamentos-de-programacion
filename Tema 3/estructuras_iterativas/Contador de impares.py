#Programa que cuenta e imprime los números impares desde 1 hasta un número entero positivo ingresado por el usuario.

numero = int(input("Ingresa un número entero positivo: "))

contador = 1

if numero <= 0:
    print("Debes ingresar un número entero positivo.")
else:
    print(f"\nNúmeros impares desde 1 hasta {numero}:")

    while True:
        if contador > numero:
            break

        print(contador)
        contador += 2
