
import re


def puede_votar(edad):
    return edad >= 18


def es_palindromo(texto):
    texto = texto.replace(" ", "").lower()

    return texto == texto[::-1]


def email_valido(email):
    patron = r'^[\w.-]+@[\w.-]+\.[a-zA-Z]{2,}$'

    return bool(re.match(patron, email))


if __name__ == "__main__":
    print("===== PRUEBAS DEL MÓDULO VALIDACIONES =====")

    edad = int(input("Ingresa tu edad: "))
    print("¿Puedes votar?:", puede_votar(edad))

    texto = input("\nIngresa un texto: ")
    print("¿Es palíndromo?:", es_palindromo(texto))

    correo = input("\nIngresa tu correo electrónico: ")
    print("¿Es válido?:", email_valido(correo))
