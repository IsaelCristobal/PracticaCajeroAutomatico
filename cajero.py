print("*** Cajero Automatico de Ciudad Gotica ***")
salir = False
saldo = 500.00

while not salir:
    print(f''' Operaciones que puedes realizar:
1. Consultar saldo
2. Retirar
4. Depositar
4. Salir''')
    opcion = float(input("Escoge una opcion: "))
    if opcion == 1:
        print(f'''Tu saldo actual es: ${saldo : .2f}\n''')
    elif opcion == 2:
        retiro = float(input("Elige una cantidad a retirar: "))
        if retiro <= saldo:
            saldo -= retiro # saldo = saldo - retiro
            print(f''' Tu saldo actual es ${saldo : .2f}\n''')
        else:
            print(f"No cuentas con saldo suficiente. Saldo actual :{saldo : .2f}\n")

        # VERSION ALTERNATIVA DE VALIDACION PARA LA CANTIDAD A RETIRAR
        # while not retiro <= saldo:
        #    print("Saldo insuficiente, eliga otra cantidad")
        #    retiro = int(float("Elige una cantidad a retirar: "))

        #saldo -= retiro
        #print(f''' Tu saldo actual es ${saldo}''')

    elif opcion == 3:
        deposito = float(input("Ingresa el monto a depositar: "))
        saldo += deposito
        print(f''' Tu saldo actual es ${saldo: .2f}\n''')
    elif opcion == 4:
        print("Saliendo del cajero automatico, hasta pronto!")
        salir = True
    else:
        print("Opcion no valida\n")