nombre = input("Nombre del cliente: ")
while not nombre.isalpha():
    nombre = input("Error. Solo letras: ")

cantidad = input("Cantidad de productos: ")
while not cantidad.isdigit() or int(cantidad) == 0:
    cantidad = input("Error. Ingrese un número mayor a 0: ")
cantidad = int(cantidad)

total = 0
total_desc = 0

for i in range(1, cantidad + 1):
    precio = input(f"Producto {i} - Precio: ")
    while not precio.isdigit():
        precio = input("Error. Ingrese un número: ")
    precio = int(precio)

    desc = input("Descuento (S/N): ").lower()
    while desc != "s" and desc != "n":
        desc = input("Error. Ingrese S o N: ").lower()

    total += precio
    if desc == "s":
        total_desc += precio * 0.9
    else:
        total_desc += precio

print(f"Cliente: {nombre}")
print(f"Total sin descuentos: ${total}")
print(f"Total con descuentos: ${total_desc:.2f}")
print(f"Ahorro: ${total - total_desc:.2f}")
print(f"Promedio por producto: ${total_desc / cantidad:.2f}")
usuario_ok = "alumno"
clave_ok = "python123"

intentos = 0
entro = False

while intentos < 3 and not entro:
    intentos += 1
    usuario = input(f"Intento {intentos}/3 - Usuario: ")
    clave = input("Clave: ")
    if usuario == usuario_ok and clave == clave_ok:
        entro = True
        print("Acceso concedido.")
    else:
        print("Error: credenciales inválidas.")

if not entro:
    print("Cuenta bloqueada")
else:
    opcion = ""
    while opcion != "4":
        print("1) Estado 2) Cambiar clave 3) Mensaje 4) Salir")
        opcion = input("Opción: ")

        if not opcion.isdigit():
            print("Error: ingrese un número válido.")
        elif int(opcion) < 1 or int(opcion) > 4:
            print("Error: opción fuera de rango.")
        elif opcion == "1":
            print("Inscripto")
        elif opcion == "2":
            nueva = input("Nueva clave: ")
            if len(nueva) < 6:
                print("Error: mínimo 6 caracteres.")
            elif nueva != input("Confirmar clave: "):
                print("Error: las claves no coinciden.")
            else:
                clave_ok = nueva
                print("Clave cambiada.")
        elif opcion == "3":
            print("¡Vos podés con Python!")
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
energia = 100
tiempo = 12
cerraduras = 0
alarma = False
codigo = ""
seguidas = 0
bloqueado = False

agente = input("Nombre del agente: ")
while not agente.isalpha():
    agente = input("Error. Solo letras: ")

while energia > 0 and tiempo > 0 and cerraduras < 3 and not bloqueado:
    print(f"\nEnergía: {energia} | Tiempo: {tiempo} | Cerraduras: {cerraduras}/3 | Alarma: {alarma}")
    print("1. Forzar cerradura  2. Hackear panel  3. Descansar")
    opcion = input("Opción: ")
    while not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 3:
        opcion = input("Error. Elija 1, 2 o 3: ")

    if opcion == "1":
        seguidas += 1
        riesgo = energia < 40
        energia -= 20
        tiempo -= 2
        if seguidas == 3:
            alarma = True
            seguidas = 0
            print("¡La cerradura se trabó! Alarma activada.")
        else:
            if riesgo:
                num = input("Riesgo de alarma. Elija un número del 1 al 3: ")
                while not num.isdigit() or int(num) < 1 or int(num) > 3:
                    num = input("Error. Elija del 1 al 3: ")
                if num == "3":
                    alarma = True
                    print("¡Alarma activada!")
            if not alarma:
                cerraduras += 1
                print("¡Cerradura abierta!")

    elif opcion == "2":
        seguidas = 0
        energia -= 10
        tiempo -= 3
        for paso in range(1, 5):
            codigo += "A"
            print(f"Hackeando... paso {paso}/4")
        if len(codigo) >= 8:
            cerraduras += 1
            codigo = ""
            print("¡Cerradura abierta por código!")

    else:
        seguidas = 0
        energia += 15
        if energia > 100:
            energia = 100
        tiempo -= 1
        if alarma:
            energia -= 10

    if alarma and tiempo <= 3 and cerraduras < 3:
        bloqueado = True

if cerraduras == 3:
    print(f"¡VICTORIA! {agente} abrió la bóveda.")
elif bloqueado:
    print("DERROTA (bloqueo por alarma).")
else:
    print("DERROTA: sin energía o sin tiempo.")
nombre = input("Nombre del Gladiador: ")
while not nombre.isalpha():
    print("Error: Solo se permiten letras.")
    nombre = input("Nombre del Gladiador: ")

vida_jugador = 100
vida_enemigo = 100
pociones = 3
dano_base = 15
dano_enemigo = 12
turno_gladiador = True

while vida_jugador > 0 and vida_enemigo > 0:
    if turno_gladiador:
        print(f"\n{nombre} (HP: {vida_jugador}) vs Enemigo (HP: {vida_enemigo}) | Pociones: {pociones}")
        print("1. Ataque Pesado  2. Ráfaga Veloz  3. Curar")
        opcion = input("Opción: ")
        while not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 3:
            print("Error: ingrese 1, 2 o 3.")
            opcion = input("Opción: ")

        if opcion == "1":
            dano = float(dano_base)
            if vida_enemigo < 20:
                dano = dano_base * 1.5
            vida_enemigo -= dano
            print(f"¡Atacaste al enemigo por {dano} puntos de daño!")
        elif opcion == "2":
            for i in range(3):
                vida_enemigo -= 5
                print(" > Golpe conectado por 5 de daño")
        else:
            if pociones > 0:
                vida_jugador += 30
                pociones -= 1
            else:
                print("¡No quedan pociones!")
        turno_gladiador = False
    else:
        vida_jugador -= dano_enemigo
        print(f"¡El enemigo te atacó por {dano_enemigo} puntos de daño!")
        turno_gladiador = True

if vida_jugador > 0:
    print(f"¡VICTORIA! {nombre} ha ganado la batalla.")
else:
    print("DERROTA. Has caído en combate.")
