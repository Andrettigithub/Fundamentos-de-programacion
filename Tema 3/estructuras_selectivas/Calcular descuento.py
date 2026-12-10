
# Programa para calcular el precio final de un producto con descuento según su precio original.

# Solicitar el precio original
precio = float(input("Ingresa el precio de tu producto: "))

# Validar el precio y calcular el descuento
if precio <= 0:
    print("Error: El precio no puede ser negativo.")

elif precio <= 100:
    descuento = 0
    print("No aplica descuento.")

elif precio <= 200:
    descuento = 0.10
    print("Descuento aplicado: 10%")

elif precio <= 500:
    descuento = 0.20
    print("Descuento aplicado: 20%")

else:
    descuento = 0.25
    print("Descuento aplicado: 25%")

# Calcular e imprimir el precio final
if precio > 0:
    precio_final = precio - (precio * descuento)
    print("Costo original: $", precio)
    print("Descuento aplicado: $", round(precio * descuento, 2))
    print("Costo final a pagar: $", round(precio_final, 2))
