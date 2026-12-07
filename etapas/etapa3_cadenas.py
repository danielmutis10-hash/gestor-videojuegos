# Listado de videojuegos de ejemplo (nombre, año, género)
VideoJuegos = [
    ("The Legend of Zelda: Ocarina of Time", 1998, "Aventura"),
    ("Cooking Mama 4", 2011, "Simulacion"),
    ("Stardew Valley", 2016, "Simulacion"),
    ("Dark Souls", 2011, "Accion"),
    ("Mario Kart DS", 2005, "Carreras"),
]


def normalizar(texto):
    # Pasamos a minUsculas y quitamos los espacios para evitar fallos
    return "".join(texto.lower().split())


def Solicitar_VideoJuego(videojuegos, texto):
    # Filtramos los juegos que coincidan con la busqueda que se pide
    busqueda = normalizar(texto)
    resultados = []

    if busqueda == "":
        return resultados

    for videojuego in videojuegos:
        titulo = videojuego[0]
        # Comprobamos si el texto buscado esta dentro del titulo
        if busqueda in normalizar(titulo):
            resultados.append(videojuego)

    return resultados


def formatear_videojuego(videojuego):
    # Formateamos la tupla con el texto mostrado
    titulo, anio, genero = videojuego
    return f"{titulo} del {anio} pertenece al genero {genero}"


def mostrar_resultados(resultados):
    # Comprobamos si la lista esta vacia o tiene elementos para mostrarlos
    if not resultados:
        print("No se ha encontrado el videojuego.")
        return

    for videojuego in resultados:
        print(formatear_videojuego(videojuego))


def main():
    # Creamos la principal
    texto = input("\nTitulo del videojuego: ")
    mostrar_resultados(Solicitar_VideoJuego(VideoJuegos, texto))


if __name__ == "__main__":
    main()
