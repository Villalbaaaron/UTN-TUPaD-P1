lunes1 = lunes2 = lunes3 = lunes4 = ""
martes1 = martes2 = martes3 = ""

operador = input("Nombre del operador: ")
while not operador.isalpha():
    operador = input("Error. Solo letras: ")

opcion = ""
while opcion != "5":
    print("\n1. Reservar  2. Cancelar  3. Ver agenda  4. Resumen  5. Cerrar")
    opcion = input("Opción: ")

    if not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 5:
        print("Error: opción inválida.")
    elif opcion == "1" or opcion == "2" or opcion == "3":
        dia = input("Día (1=Lunes, 2=Martes): ")
        while dia != "1" and dia != "2":
            dia = input("Error. Elija 1 o 2: ")

        if opcion == "3":
            if dia == "1":
                print("Turno 1:", lunes1 or "(libre)")
                print("Turno 2:", lunes2 or "(libre)")
                print("Turno 3:", lunes3 or "(libre)")
                print("Turno 4:", lunes4 or "(libre)")
            else:
                print("Turno 1:", martes1 or "(libre)")
                print("Turno 2:", martes2 or "(libre)")
                print("Turno 3:", martes3 or "(libre)")
        else:
            paciente = input("Nombre del paciente: ")
            while not paciente.isalpha():
                paciente = input("Error. Solo letras: ")

            if opcion == "1":  # reservar
                if dia == "1":
                    if paciente == lunes1 or paciente == lunes2 or paciente == lunes3 or paciente == lunes4:
                        print("Error: ya tiene turno ese día.")
                    elif lunes1 == "":
                        lunes1 = paciente
                    elif lunes2 == "":
                        lunes2 = paciente
                    elif lunes3 == "":
                        lunes3 = paciente
                    elif lunes4 == "":
                        lunes4 = paciente
                    else:
                        print("No hay cupos el lunes.")
                else:
                    if paciente == martes1 or paciente == martes2 or paciente == martes3:
                        print("Error: ya tiene turno ese día.")
                    elif martes1 == "":
                        martes1 = paciente
                    elif martes2 == "":
                        martes2 = paciente
                    elif martes3 == "":
                        martes3 = paciente
                    else:
                        print("No hay cupos el martes.")
            else:  # cancelar
                if dia == "1":
                    if lunes1 == paciente:
                        lunes1 = ""
                    elif lunes2 == paciente:
                        lunes2 = ""
                    elif lunes3 == paciente:
                        lunes3 = ""
                    elif lunes4 == paciente:
                        lunes4 = ""
                    else:
                        print("No se encontró el paciente.")
                else:
                    if martes1 == paciente:
                        martes1 = ""
                    elif martes2 == paciente:
                        martes2 = ""
                    elif martes3 == paciente:
                        martes3 = ""
                    else:
                        print("No se encontró el paciente.")
    elif opcion == "4":
        ocup_l = 0
        if lunes1 != "":
            ocup_l += 1
        if lunes2 != "":
            ocup_l += 1
        if lunes3 != "":
            ocup_l += 1
        if lunes4 != "":
            ocup_l += 1
        ocup_m = 0
        if martes1 != "":
            ocup_m += 1
        if martes2 != "":
            ocup_m += 1
        if martes3 != "":
            ocup_m += 1

        print(f"Lunes: {ocup_l} ocupados, {4 - ocup_l} disponibles")
        print(f"Martes: {ocup_m} ocupados, {3 - ocup_m} disponibles")
        if ocup_l > ocup_m:
            print("Día con más turnos: Lunes")
        elif ocup_m > ocup_l:
            print("Día con más turnos: Martes")
        else:
            print("Empate")

print("Sistema cerrado.")
