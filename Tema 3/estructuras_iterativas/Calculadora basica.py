
# Calculadora básica con menú de opciones

while True:
    print("\n===== CALCULADORA =====")
    print("\n         MENÚ")
    print("1. Suma")
    print("2. Resta")
    print("3. Multiplicación")
    print("4. División")
    print("5. Salir")

    opcion = input("\nSelecciona un número del menú: ")

    if opcion == "5":
        print("¡Hasta pronto!")
        break

    if opcion in ["1", "2", "3", "4"]:
        num1 = float(input("Ingresa el primer número: "))
        num2 = float(input("Ingresa el segundo número: "))

        match opcion:
            case "1":
                resultado = num1 + num2
                print(f"Resultado de la suma: {resultado}")

            case "2":
                resultado = num1 - num2
                print(f"Resultado de la resta: {resultado}")

            case "3":
                resultado = num1 * num2
                print(f"Resultado de la multiplicación: {resultado}")

            case "4":
                if num2 != 0:
                    resultado = num1 / num2
                    print(f"Resultado de la división: {resultado}")
                else:
                    print("Error: No se puede dividir entre cero.")

    else:
        print("Opción no válida. Intenta nuevamente.")

    continuar = input("\n¿Deseas realizar otra operación? (s/n): ").lower()

    if continuar != "s":
        print("¡Hasta pronto!")
        break
