
# Programa para determinar la estación del año según el número del mes
#Se usa match-case para detereminar la estación del año

# Solicitamos el número del mes
mes = int(input("Ingresa el número del mes para saber en qué época está (1-12): "))

#Se determina la estación del año
match mes:
    case 3 | 4 | 5:
        print("La estación es: Primavera")

    case 6 | 7 | 8:
        print("La estación es: Verano")

    case 9 | 10 | 11:
        print("La estación es: Otoño")

    case 12 | 1 | 2:
        print("La estación es: Invierno")

    case _:
        print("Error: Ingresa un número de mes válido (1-12).")
