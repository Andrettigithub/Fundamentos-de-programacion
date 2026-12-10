# Programa para convertir grados Celsius a otros sistemas de temperatura
#Usando match-case para seleccionar la opción de conversión y aplicar la fórmula correspondiente.

# Solicitar la temperatura
celsius = float(input("Ingresa la temperatura en grados Celsius: "))

# Mostrar menú de opciones
print("\n--- ELIGE A QUÉ SISTEMA DE TEMPERATURA CONVERTIR ---")
print("1. Convertir a grados Fahrenheit")
print("2. Convertir a grados Kelvin")

opcion = int(input("Selecciona una opción (1-2): "))

# Realizar la conversión
match opcion:
    case 1:
        fahrenheit = (celsius * 9/5) + 32
        print("Temperatura en Fahrenheit:", round(fahrenheit, 2), "°F")

    case 2:
        kelvin = celsius + 273.15
        print("Temperatura en Kelvin:", round(kelvin, 2), "K")

    case _:
        print("Error: Opción no válida. Selecciona 1 o 2.")
