from menu import mostrar_menu
from operaciones import ejecutar_operacion

# Reto Calculadora
salir = False

# 1. Solicitar el menu en una funcion
# 2. Solicitar los valores de los operadores en una funcion
# 3. La operacion aa ejecutar va en otra funcion por separado

print("*** Calculadora en Python con funciones***")

while not salir:
    opcion = mostrar_menu()
    salir = ejecutar_operacion(opcion,salir)




