#Programa que genera una secuencia aritmética a partir de un primer número, una diferencia y un número máximo.

primer_numero = int(input("Ingresa el primer número: "))
diferencia = int(input("Ingresa la diferencia: "))
maximo = int(input("Ingresa el número máximo: "))

contador = primer_numero

print("\nSecuencia aritmética:")

while True:
    if contador > maximo:
        break

    print(contador, end=" ")
    contador += diferencia

print()
