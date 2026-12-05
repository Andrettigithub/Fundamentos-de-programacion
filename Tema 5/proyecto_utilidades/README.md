
# Proyecto de utilidades en Python

## Descripción
Programa que agrupa funciones y modulos

## Estructura
- utilidades.py: contiene las funciones.
- main.py: programa principal.
- README.md: documentación.

## Funciones de fechas

- fecha_semana_despues(fecha_str):
  Devuelve la fecha una semana después.

- fecha_mes_antes(fecha_str):
  Devuelve la fecha de un mes antes.

## Funciones de texto

- comparar_cadenas(cad1, cad2):
  Compara dos cadenas y devuelve una tupla con tres
  valores booleanos:
  1. Si tienen la misma longitud.
  2. Si son exactamente iguales.
  3. Si son iguales ignorando mayúsculas.

- contar_palabra(texto, palabra):
  Cuenta las veces que aparece una palabra en el texto ingresado,
  ignorando mayúsculas.

- nombre_mayusculas(nombre):
  Convierte el nombre ingresado a mayúsculas.

## Requisitos
- Python 3
- python-dateutil

Instalación:
pip install python-dateutil

## Ejecución
Desde la carpeta del proyecto ejecutar:

python main.py

El programa se repetirá hasta escribir "salir".
