# Definimos la funcion de mostrar_menu
def mostrar_menu():
    menu = [{'opcion': 1, 'operacion': 'Suma'},
        {'opcion': 2, 'operacion': 'Resta'},
        {'opcion': 3, 'operacion': 'Multiplicacion'},
        {'opcion': 4, 'operacion': 'Division'},
        {'opcion': 5, 'operacion': 'Salir'}]

    print("Opciones que puedes realizar: ")
    for menu_opcion in menu:
        print(f"\tOpcion {menu_opcion['opcion']}.- {menu_opcion['operacion']}")

    opcion = int(input("Elige una opcion: "))

    return opcion