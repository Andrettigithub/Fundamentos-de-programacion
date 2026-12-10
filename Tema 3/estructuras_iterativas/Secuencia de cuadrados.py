#Programa que calcula los cuadrados de los números desde 1 hasta el número entero positivo ingresado por el usuario.
numero = int(input("Ingresa un número entero positivo: "))

i = 1

if numero <= 0:
    print("Error: Debes ingresar un número entero positivo.")
else:
    print(f"\nCuadrados de los números desde 1 hasta {numero}:")

    while True:
        if i > numero:
            break

        print(f"{i} ** 2 = {i ** 2}")
        i += 1
