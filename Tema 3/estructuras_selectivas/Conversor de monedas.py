
# Programa conversor de monedas de peso mexicano a otras divisas
#Usando el tipo de cambio a fecha de 10 de diciembre de 2026

# Tasas de cambio (1 peso mexicano)
USD = 0.05054
EUR = 0.04644
THB = 1.7027
JPY = 8.13
KRW = 66.70
AUD = 0.07666
PEN = 0.1700
CAD = 0.07225
VES = 47.35
ARS = 82.00

# Solicitar cantidad en pesos mexicanos
pesos = float(input("Ingresa la cantidad en pesos mexicanos a convertir: "))

# Menú de opciones
print("\n--- ELIGE TU DIVISA ---")
print("1. Dólar (USD)")
print("2. Euro (EUR)")
print("3. Bath (THB)")
print("4. Yen (JPY)")
print("5. Won (KRW)")
print("6. Dólar Australiano (AUD)")
print("7. Sol (PEN)")
print("8. Dólar Canadiense (CAD)")
print("9. Bolívar (VES)")
print("10. Peso Argentino (ARS)")

# Ingresa la opción del menú
opcion = int(input("\nSelecciona una opción (1-10): "))

# Realizar conversión
match opcion:
    case 1:
        resultado = pesos * USD
        moneda = "Dólares (USD)"

    case 2:
        resultado = pesos * EUR
        moneda = "Euros (EUR)"

    case 3:
        resultado = pesos * THB
        moneda = "Bath (THB)"

    case 4:
        resultado = pesos * JPY
        moneda = "Yen (JPY)"

    case 5:
        resultado = pesos * KRW
        moneda = "Won (KRW)"

    case 6:
        resultado = pesos * AUD
        moneda = "Dólares Australianos (AUD)"

    case 7:
        resultado = pesos * PEN
        moneda = "Soles (PEN)"

    case 8:
        resultado = pesos * CAD
        moneda = "Dólares Canadienses (CAD)"

    case 9:
        resultado = pesos * VES
        moneda = "Bolívares (VES)"

    case 10:
        resultado = pesos * ARS
        moneda = "Pesos Argentinos (ARS)"

    case _:
        resultado = None
        print("Error: Selecciona una opción válida del 1 al 10.")

# Mostrar resultado
if resultado is not None:
    print("\n--- RESULTADO DE LA CONVERSIÓN ---")
    print("Cantidad en pesos mexicanos: $", pesos, "MXN")
    print("Divisa seleccionada:", moneda)
    print("Cantidad convertida:", round(resultado, 2))
