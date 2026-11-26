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
