"""
Archivo: main.py

Archivo principal del sistema de gestión de mangas.
Aquí se ejecuta el menú y se controlan las opciones del usuario.
"""

from sistema_registro.mangas import (
    registrar_manga,
    buscar_manga,
    mostrar_mangas,
    eliminar_manga,
    editar_tomos,
    mostrar_total_tomos
)

from sistema_registro.menu import mostrar_menu


def main():
    """
    Función principal que mantiene el sistema en ejecución
    hasta que el usuario decida salir.
    """

    while True:
        mostrar_menu()
        opcion = input("Ingrese una opción: ").strip()

        if opcion == "1":
            registrar_manga()

        elif opcion == "2":
            buscar_manga()

        elif opcion == "3":
            mostrar_mangas()

        elif opcion == "4":
            # Confirmación antes de eliminar
            confirmacion = input("¿Seguro que desea eliminar un manga? (s/n): ").strip().lower()
            if confirmacion == "s":
                eliminar_manga()
            else:
                print("Operación cancelada.")

        elif opcion == "5":
            editar_tomos()

        elif opcion == "6":
            mostrar_total_tomos()

        elif opcion == "7":
            print("Gracias por usar el sistema de gestión de mangas 📚")
            break

        else:
            print("❌ La opción ingresada no es válida")


if __name__ == "__main__":
    main()
