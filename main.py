"""
Laboratorio 12 - Funciones Lambda en Python
Menu Principal para ejecutar los ejercicios

Autor: Juan Cruz - 23110
Fecha: 2025
"""

import sys


def clear_screen():
    """Limpia la pantalla (simulado con saltos de linea)."""
    print("\n" * 2)


def print_header():
    """Imprime el encabezado del menu."""
    print("=" * 70)
    print("LABORATORIO 12 - FUNCIONES LAMBDA EN PYTHON")
    print("Autor: Juan Cruz - 23110")
    print("=" * 70)


def print_menu():
    """Muestra el menu principal."""
    print("\n[MENU PRINCIPAL]")
    print()
    print("1. Ejercicio 1 - Ordenar lista de diccionarios por clave")
    print("2. Ejercicio 2 - Potencia n-esima de cada elemento")
    print("3. Ejercicio 3 - Transpuesta de una matriz")
    print("4. Ejercicio 4 - Eliminar elementos indicados de una lista")
    print("5. Ejecutar TODOS los ejercicios")
    print("0. Salir")
    print()


def run_exercise_1():
    """Ejecuta el ejercicio 1."""
    from ej1_sort_dicts import test_sort_dicts
    test_sort_dicts()


def run_exercise_2():
    """Ejecuta el ejercicio 2."""
    from ej2_powers import test_nth_power
    test_nth_power()


def run_exercise_3():
    """Ejecuta el ejercicio 3."""
    from ej3_transpose import test_transpose
    test_transpose()


def run_exercise_4():
    """Ejecuta el ejercicio 4."""
    from ej4_remove_items import test_remove_items
    test_remove_items()


def run_all_exercises():
    """Ejecuta todos los ejercicios en secuencia."""
    print("\n" + "=" * 70)
    print("EJECUTANDO TODOS LOS EJERCICIOS")
    print("=" * 70)

    print("\n[1/4] Ejecutando Ejercicio 1...")
    run_exercise_1()
    input("\nPresiona ENTER para continuar al siguiente ejercicio...")

    print("\n[2/4] Ejecutando Ejercicio 2...")
    run_exercise_2()
    input("\nPresiona ENTER para continuar al siguiente ejercicio...")

    print("\n[3/4] Ejecutando Ejercicio 3...")
    run_exercise_3()
    input("\nPresiona ENTER para continuar al siguiente ejercicio...")

    print("\n[4/4] Ejecutando Ejercicio 4...")
    run_exercise_4()

    print("\n" + "=" * 70)
    print("TODOS LOS EJERCICIOS HAN SIDO EJECUTADOS EXITOSAMENTE")
    print("=" * 70)


def main():
    """Funcion principal del menu."""
    while True:
        clear_screen()
        print_header()
        print_menu()

        try:
            opcion = input("Selecciona una opcion [0-5]: ").strip()

            if opcion == "0":
                print("\nSaliendo del programa...")
                print("Gracias por usar el Laboratorio 12!")
                sys.exit(0)

            elif opcion == "1":
                clear_screen()
                run_exercise_1()
                input("\nPresiona ENTER para volver al menu...")

            elif opcion == "2":
                clear_screen()
                run_exercise_2()
                input("\nPresiona ENTER para volver al menu...")

            elif opcion == "3":
                clear_screen()
                run_exercise_3()
                input("\nPresiona ENTER para volver al menu...")

            elif opcion == "4":
                clear_screen()
                run_exercise_4()
                input("\nPresiona ENTER para volver al menu...")

            elif opcion == "5":
                clear_screen()
                run_all_exercises()
                input("\nPresiona ENTER para volver al menu...")

            else:
                print("\n[ERROR] Opcion invalida. Por favor selecciona un numero entre 0 y 5.")
                input("Presiona ENTER para continuar...")

        except KeyboardInterrupt:
            print("\n\nPrograma interrumpido por el usuario.")
            print("Saliendo...")
            sys.exit(0)

        except Exception as e:
            print(f"\n[ERROR] Ocurrio un error: {e}")
            input("Presiona ENTER para continuar...")


if __name__ == "__main__":
    main()
