
# Programa para contar las letras "a" en una palabra usando "for"

# Solicitamos una palabra al usuario
palabra = input("Ingresa una palabra: ")
contador = 0

# Recorrer cada letra de la palabra
for letra in palabra:

    if letra.lower() == "a":
        contador += 1

# Mostramos cuantas "a" hay en la palabra
print(f"La letra 'a' aparece {contador} veces en la palabra '{palabra}'.")
