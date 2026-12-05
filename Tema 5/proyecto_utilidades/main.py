
import utilidades


while True:
    print("\n===== PROGRAMA DE MÓDULOS =====")

    opcion = input("\nPresiona ENTER para continuar o escribe 'salir' para terminar: ")

    if opcion.lower().strip() == "salir":
        print("¡Hasta luego!")
        break

    # PEDIMOS FECHA
    fecha = input("\nIngresa una fecha (YYYY-MM-DD): ")

    # SOLICITAR CADENAS
    cad1 = input("Ingresa la primera palabra: ")
    cad2 = input("Ingresa la segunda palabra: ")

    # INGRESAR TEXTO Y PALABRA A BUSCAR
    texto = input("Ingresa un texto: ")
    palabra = input("Ingresa la palabra que deseas contar en el texto: ")

    # PEDIR NOMBRE
    nombre = input("Ingresa tu nombre completo: ")

    # EJECUTAR FUNCIONES
    semana = utilidades.fecha_semana_despues(fecha)
    mes = utilidades.fecha_mes_antes(fecha)

    comparacion = utilidades.comparar_cadenas(cad1, cad2)

    cantidad = utilidades.contar_palabra(texto, palabra)

    nombre_convertido = utilidades.nombre_mayusculas(nombre)

    # MOSTRAR RESULTADOS
    if __name__ == "__main__":
        print("\n===== RESULTADOS =====")

        print("\nFECHAS")
        print("Fecha original:", fecha)
        print("Una semana después:", semana)
        print("Un mes antes:", mes)

        print("\nCOMPARACION DE CADENAS")
        print("¿Tienen la misma longitud?:", comparacion[0])
        print("¿Son exactamente iguales?:", comparacion[1])
        print("¿Son iguales ignorando mayúsculas?:", comparacion[2])

        print("\nCONTEO DE PALABRAS")
        print(f"La palabra '{palabra}' aparece {cantidad} veces.")

        print("\nCONVERSION DE NOMBRE")
        print("Nombre original:", nombre)
        print("Nombre en mayúsculas:", nombre_convertido)

        print("\n========================")
