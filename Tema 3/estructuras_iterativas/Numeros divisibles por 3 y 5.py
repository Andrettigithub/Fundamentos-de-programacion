# Programa para encontrar números divisibles por 3 y 5

# Recorremos los números del 1 al 100
print("Números divisibles por 3 y 5 entre el 1 y 100:")

for i in range(1, 101):

    # Comprobamos cuales son divisibles entre 3 y 5
    if i % 3 == 0 and i % 5 == 0:
        print(i)
