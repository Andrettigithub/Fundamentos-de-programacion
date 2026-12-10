
# Programa para brindar información sobre diferentes temas dentro de una minipedia utilizando estructuras selectivas (match-case).

# Solicitar el tema al usuario
tema = input("Ingresa un tema de tu interés como Minecraft, Messi, Marvel (MCU), Bob Esponja, Shakira o Inception: ").strip().lower()

# Buscar información utilizando match-case
match tema:

    case "minecraft":
        nombre = "Minecraft"
        creador = "Markus Persson (Notch)"
        lanzamiento = 2011
        categoria = "Videojuegos"
        informacion = "Minecraft es un juego de mundo abierto donde los jugadores pueden construir y explorar mundos. Es conocido por su estilo de bloques y su creatividad ilimitada."

    case "messi":
        nombre = "Lionel Andrés Messi Cuccittini"
        creador = "Argentina"
        lanzamiento = 1987
        categoria = "Fútbol"
        informacion = "Es considerado uno de los mejores futbolistas de la historia. Ha ganado 8 Balones de Oro y jugado en clubes como Barcelona, Paris Saint-Germain y actualmente en Inter Miami."

    case "marvel" | "mcu":
        nombre = "Marvel Cinematic Universe (MCU)"
        creador = "Marvel Studios"
        lanzamiento = 2008
        categoria = "Cine"
        informacion = "Es una franquicia cinematográfica que conecta historias de personajes como Iron Man, Thor, Hulk y Spider-Man basadas en los cómics de Marvel. Ha producido numerosas películas y series de televisión."

    case "bob esponja":
        nombre = "Bob Esponja"
        creador = "Stephen Hillenburg"
        lanzamiento = 1999
        categoria = "Caricaturas"
        informacion = "Narra las aventuras de una esponja marina que vive en Fondo de Bikini y trabaja en el restaurante Crustáceo Cascarudo y vive aventuras junto con sus diferentes amigos en Fondo de Bikini."

    case "shakira":
        nombre = "Shakira"
        creador = "Colombia"
        lanzamiento = 1990
        categoria = "Cantante y compositora"
        informacion = "Es una artista internacional reconocida por canciones como Hips Don't Lie, Waka Waka y Antología. Su trayectoria incluye múltiples premios Grammy y Latin Grammy, así como una influencia significativa en la música pop y latina."

    case "inception":
        nombre = "Inception (El origen)"
        creador = "Christopher Nolan"
        lanzamiento = 2010
        categoria = "Cine"
        informacion = "Un grupo de especialistas se introduce en los sueños de otras personas para robar o implantar ideas."

    case _:
        nombre = None
        print("\nLo sentimos, no tenemos información sobre ese tema.")

# Mostrar información
if nombre is not None:
    print("\n========== INFORMACIÓN DEL TEMA ==========")
    print(f"Nombre: {nombre}")
    print(f"Autor, creador o país de origen: {creador}")
    print(f"Año de nacimiento o lanzamiento: {lanzamiento}")
    print(f"Categoría: {categoria}")
    print(f"Información: {informacion}")
    print("==========================================")
