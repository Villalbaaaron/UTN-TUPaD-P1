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
