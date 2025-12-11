from valor import pedir_valores

# Definimos la funcion para ejecutar la operacion solicitada
def ejecutar_operacion(opcion, salir):
    valor_1 = valor_2 = resultado = 0

    # Solicitamos los valores
    if opcion >= 1 and opcion <= 4:
        valor_1, valor_2 = pedir_valores()

    # Revisamos el tipo de operacion a realizar
    if opcion == 1:
        resultado = valor_1 + valor_2 #Suma
        print(f'{valor_1} + {valor_2} = {resultado:.2f}\n')
    elif opcion == 2:
        resultado = valor_1 - valor_2 #Resta
        print(f'{valor_1} - {valor_2} = {resultado:.2f}')
    elif opcion == 3:
        resultado = valor_1 * valor_2 #Multiplicacion
        print(f'{valor_1} * {valor_2} = {resultado:.2f}\n')
    elif opcion == 4:
        resultado = valor_1 / valor_2 # Division
        print(f'{valor_1} / {valor_2} = {resultado:.2f}\n')
    elif opcion == 5:
        salir = True
        return salir
    else:
        print("Opcion no valida")