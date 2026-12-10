
# Programa que calcula la media de números positivos

suma = 0
contador = 0

# Solicitamos el primer número
numero = float(input("Ingresa un número: "))

# Repetir mientras el número no sea negativo
while numero >= 0:

    if numero > 0:
        suma += numero
        contador += 1

    # Solicitamos otro número
    numero = float(input("Ingresa otro número: "))


print("\nSe ingresó un número negativo, el programa ha finalizado.")
print("\n===== RESULTADOS =====")

if contador > 0:
    media = suma / contador
    print(f"Suma de los números positivos ingresados: {suma}")
    print(f"Cantidad de números positivos ingresados: {contador}")
    print(f"La media es: {round(media, 2)}")

else:
    print("No se ingresaron números positivos.")
    print("No es posible calcular la media.")
