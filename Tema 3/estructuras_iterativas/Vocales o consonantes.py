
# Programa que identifica vocales y consonantes

# Pedimos la primera letra
letra = input("Ingresa una letra: ")

# Repetir hasta que se ingrese un espacio
while letra != " ":

    # Convertimos la letra a minúscula
    letra = letra.lower()

    if letra in "aeiou":
        print("Es una vocal.")

    elif letra.isalpha() and len(letra) == 1:
        print("Es una consonante.")

    else:
        print("Ingresa solamente una letra.")

    # Solicita otra letra
    letra = input("\nIngresa otra letra: ")

print("\nPrograma finalizado, se detectó un espacio.")