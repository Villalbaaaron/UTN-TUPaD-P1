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
