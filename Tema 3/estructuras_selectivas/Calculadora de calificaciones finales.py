
# Calculadora de calificaciones
#El programa pide al estudiante 3 calificaciones para calcular la calificación final y determinar si aprobó o reprobó.
#Solicita la calificación de actividades parciales, proyecto y examen final



# Solicita las calificaciones
parciales = float(input("Ingresa la calificación de tus actividades parciales (0-100): "))
proyecto = float(input("Ingresa la calificación de tu proyecto (0-100): "))
examen = float(input("Ingresa la calificación del examen final (0-100): "))

# Validamos que las calificaciones estén en el rango de 0 a 100
if (parciales >= 0 and parciales <= 100 and
    proyecto >= 0 and proyecto <= 100 and
    examen >= 0 and examen <= 100):

    # Calcula la calificación final
    calificacion_final = (parciales * 0.40) + (proyecto * 0.30) + (examen * 0.30)

    # Muestra la calificación final
    print("Calificación final:", round(calificacion_final, 2))

    if calificacion_final >= 70:
        print("Felicidades por aprobar")
    else:
        print("Reprobado")

else:
    print("\nError: Las calificaciones deben estar entre 0 y 100.")
