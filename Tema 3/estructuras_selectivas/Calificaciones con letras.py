# Programa para evaluar usando letras según la calificación ingresada por el estudiante

# Pedimos la califación
calificacion = float(input("Ingresa tu calificación (0-100): "))

# Asignamos la letra correspondiente según la calificación usando if y else
if calificacion > 100 or calificacion < 0:
    print("Error: La calificación debe estar entre 0 y 100.")

elif calificacion >= 90:
    print("Tu calificación es: A")

elif calificacion >= 80:
    print("Tu calificación es: B")

elif calificacion >= 70:
    print("Tu calificación es: C")

elif calificacion >= 60:
    print("Tu calificación es: D")

else:
    print("Tu calificación es: F")
