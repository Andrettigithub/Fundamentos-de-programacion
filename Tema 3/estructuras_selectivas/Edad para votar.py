
# Programa para verificar si una persona puede votar
#Pedimos la edad a la persona y usamos if y else para determinar si puede votar o no.


edad = int(input("Hola, ingresa tu edad: "))

# Validar la edad
if edad <= 0:
    print("Error: La edad no puede ser negativa o cero.")

elif edad >= 18:
    print("Eres mayor de edad y puedes votar.")

else:
    print("No tienes edad suficiente para votar todavía.")
