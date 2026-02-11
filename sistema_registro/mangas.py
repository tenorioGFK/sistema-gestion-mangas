"""
MÓDULO: mangas.py
Sistema de Gestión de Mangas

Este módulo contiene todas las funciones relacionadas con la
manipulación de datos del sistema:

- Registrar manga
- Buscar manga
- Mostrar mangas
- Eliminar manga
- Calcular total de tomos (función recursiva)
"""


# Lista donde se guardan todos los mangas
mangas = []

# Set para evitar que se repitan títulos
titulos_registrados = set()

# Tupla con los géneros permitidos (no se pueden modificar)
GENEROS = ("shonen", "shojo", "seinen", "josei", "kodomo")


# ==============================
# REGISTRAR MANGA
# ==============================

def registrar_manga():
    """
    Esta función permite agregar un nuevo manga.
    Se valida que no esté repetido y que los datos sean correctos.
    """

    print("------ REGISTRAR MANGA ------")

    titulo = input("Ingrese el título del manga: ").strip().lower()

    # Validamos que no esté repetido usando el set
    if titulo in titulos_registrados:
        print("❌ Este manga ya está registrado")
        return

    autor = input("Ingrese el autor: ").strip()

    # Validación para que los tomos sean número
    while True:
        try:
            tomos = int(input("Ingrese cantidad de tomos: "))
            if tomos <= 0:
                print("Debe ser mayor a 0")
                continue
            break
        except ValueError:
            print("Debe ingresar un número válido")

    genero = input(f"Ingrese género {GENEROS}: ").strip().lower()

    # Validamos que el género esté dentro de la tupla
    if genero not in GENEROS:
        print("❌ Género no válido")
        return

    # Creamos el diccionario del manga
    manga = {
        "titulo": titulo,
        "autor": autor,
        "tomos": tomos,
        "genero": genero
    }

    # Lo agregamos a la lista
    mangas.append(manga)

    # Guardamos el título en el set
    titulos_registrados.add(titulo)

    print(f"✅ Manga '{titulo}' registrado correctamente")



def buscar_manga():
    """
    Busca un manga por su título.
    Si lo encuentra, lo muestra.
    """

    print("------ BUSCAR MANGA ------")
    titulo_buscar = input("Ingrese el título: ").strip().lower()

    for manga in mangas:
        if manga["titulo"] == titulo_buscar:
            print("✅ Manga encontrado")
            print(f"Título: {manga['titulo']}")
            print(f"Autor: {manga['autor']}")
            print(f"Tomos: {manga['tomos']}")
            print(f"Género: {manga['genero']}")
            return manga  # usamos return

    print("❌ Manga no encontrado")
    return None



def mostrar_mangas():
    """
    Muestra todos los mangas guardados en la lista.
    """

    print("------ LISTA DE MANGAS ------")

    if len(mangas) == 0:
        print("❌ No hay mangas registrados")
        return

    for manga in mangas:
        print(f"Título: {manga['titulo']}")
        print(f"Autor: {manga['autor']}")
        print(f"Tomos: {manga['tomos']}")
        print(f"Género: {manga['genero']}")
        print("-" * 30)



def eliminar_manga():
    """
    Elimina un manga según el título ingresado.
    """

    print("------ ELIMINAR MANGA ------")
    titulo_eliminar = input("Ingrese el título a eliminar: ").strip().lower()

    for manga in mangas:
        if manga["titulo"] == titulo_eliminar:
            mangas.remove(manga)
            titulos_registrados.remove(titulo_eliminar)
            print("✅ Manga eliminado correctamente")
            return

    print("❌ Manga no encontrado")

    # ==============================
# EDITAR TOMOS
# ==============================

def editar_tomos():
    """
    Permite modificar la cantidad de tomos de un manga
    sin eliminarlo completamente.
    """

    print("------ EDITAR TOMOS ------")
    titulo_buscar = input("Ingrese el título del manga a modificar: ").strip().lower()

    for manga in mangas:
        if manga["titulo"] == titulo_buscar:
            print(f"Tomos actuales: {manga['tomos']}")

            while True:
                try:
                    nuevos_tomos = int(input("Ingrese la nueva cantidad de tomos: "))
                    if nuevos_tomos <= 0:
                        print("Debe ser mayor a 0")
                        continue
                    break
                except ValueError:
                    print("Debe ingresar un número válido")

            manga["tomos"] = nuevos_tomos
            print("✅ Cantidad de tomos actualizada correctamente")
            return

    print("❌ Manga no encontrado")




def total_tomos_recursivo(lista, indice=0):
    """
    Esta función calcula el total de tomos usando recursividad.
    Va sumando uno por uno hasta terminar la lista.
    """

    # Caso base: cuando llega al final
    if indice >= len(lista):
        return 0

    # Caso recursivo: suma el actual + el siguiente
    return lista[indice]["tomos"] + total_tomos_recursivo(lista, indice + 1)


def mostrar_total_tomos():
    """
    Muestra el total de tomos registrados.
    """

    if len(mangas) == 0:
        print("❌ No hay mangas registrados")
        return

    total = total_tomos_recursivo(mangas)
    print(f"📚 Total de tomos registrados: {total}")
