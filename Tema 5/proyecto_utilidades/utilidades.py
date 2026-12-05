
from datetime import datetime, timedelta
from dateutil.relativedelta import relativedelta


# PARA LAS FECHAS

def fecha_semana_despues(fecha_str):
    fecha = datetime.strptime(fecha_str, "%Y-%m-%d")
    nueva_fecha = fecha + timedelta(weeks=1)
    return nueva_fecha.strftime("%Y-%m-%d")


def fecha_mes_antes(fecha_str):
    fecha = datetime.strptime(fecha_str, "%Y-%m-%d")
    nueva_fecha = fecha - relativedelta(months=1)
    return nueva_fecha.strftime("%Y-%m-%d")


# PARA LAS CADENAS

def comparar_cadenas(cad1, cad2):
    misma_longitud = len(cad1) == len(cad2)
    son_iguales = cad1 == cad2
    iguales_sin_mayusculas = cad1.lower() == cad2.lower()

    return (misma_longitud, son_iguales, iguales_sin_mayusculas)

# PARA EL TEXTO

def contar_palabra(texto, palabra):
    return texto.lower().split().count(palabra.lower())

# PARA EL NOMBRE

def nombre_mayusculas(nombre):
    return nombre.upper()
