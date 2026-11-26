# Programación I - Unidad 2: Estructuras condicionales
# Trabajo práctico

# Ejercicio 1 - Mayoría de edad
print("--- Ejercicio 1 ---")
edad = int(input("Ingrese su edad: "))
if edad >= 18:
    print("Es mayor de edad")

# Ejercicio 2 - Aprobado o desaprobado
print("\n--- Ejercicio 2 ---")
nota = float(input("Ingrese su nota: "))
if nota >= 6:
    print("Aprobado")
else:
    print("Desaprobado")

# Ejercicio 3 - Número par
print("\n--- Ejercicio 3 ---")
numero = int(input("Ingrese un número entero: "))
if numero % 2 == 0:
    print("Ha ingresado un número par")
else:
    print("Por favor, ingrese un número par")

# Ejercicio 4 - Categoría según la edad
print("\n--- Ejercicio 4 ---")
edad = int(input("Ingrese su edad: "))
if edad < 12:
    print("Niño/a")
elif edad < 18:
    print("Adolescente")
elif edad < 30:
    print("Adulto/a joven")
else:
    print("Adulto/a")

# Ejercicio 5 - Longitud de la contraseña
print("\n--- Ejercicio 5 ---")
contrasena = input("Ingrese una contraseña (entre 8 y 14 caracteres): ")
if 8 <= len(contrasena) <= 14:
    print("Ha ingresado una contraseña correcta")
else:
    print("Por favor, ingrese una contraseña de entre 8 y 14 caracteres")

# Ejercicio 6 - Consumo de energía
print("\n--- Ejercicio 6 ---")
consumo = float(input("Ingrese el consumo mensual en kWh: "))
if consumo < 150:
    print("Consumo bajo")
elif consumo <= 300:
    print("Consumo medio")
else:
    print("Consumo alto")

# Mensaje adicional si supera los 500 kWh
if consumo > 500:
    print("Considere medidas de ahorro energético")

# Ejercicio 7 - Frase terminada en vocal
print("\n--- Ejercicio 7 ---")
frase = input("Ingrese una frase o palabra: ")
if len(frase) > 0 and frase[-1] in "aeiouAEIOU":
    frase = frase + "!"
print(frase)

# Ejercicio 8 - Nombre en mayúsculas o minúsculas
print("\n--- Ejercicio 8 ---")
nombre = input("Ingrese su nombre: ")
opcion = int(input("Elija una opción (1: mayúsculas, 2: minúsculas, 3: primera letra mayúscula): "))
if opcion == 1:
    print(nombre.upper())
elif opcion == 2:
    print(nombre.lower())
elif opcion == 3:
    print(nombre.title())
else:
    print("Opción inválida. Debe ingresar 1, 2 o 3")

# Ejercicio 9 - Escala de Richter
print("\n--- Ejercicio 9 ---")
magnitud = float(input("Ingrese la magnitud del terremoto: "))
if magnitud < 3:
    print("Muy leve (imperceptible)")
elif magnitud < 4:
    print("Leve (ligeramente perceptible)")
elif magnitud < 5:
    print("Moderado (sentido por personas, pero generalmente no causa daños)")
elif magnitud < 6:
    print("Fuerte (puede causar daños en estructuras débiles)")
elif magnitud < 7:
    print("Muy fuerte (puede causar daños significativos)")
else:
    print("Extremo (puede causar graves daños a gran escala)")

# Ejercicio 10 - Estaciones del año
print("\n--- Ejercicio 10 ---")
hemisferio = input("¿En qué hemisferio se encuentra? (N/S): ").upper()
mes = int(input("Ingrese el mes (número): "))
dia = int(input("Ingrese el día (número): "))

# Se determina el período del año (el 1.º cruza el fin de año)
if (mes == 12 and dia >= 21) or mes == 1 or mes == 2 or (mes == 3 and dia <= 20):
    periodo = 1  # 21/12 al 20/03
elif (mes == 3 and dia >= 21) or mes == 4 or mes == 5 or (mes == 6 and dia <= 20):
    periodo = 2  # 21/03 al 20/06
elif (mes == 6 and dia >= 21) or mes == 7 or mes == 8 or (mes == 9 and dia <= 20):
    periodo = 3  # 21/06 al 20/09
else:
    periodo = 4  # 21/09 al 20/12

if hemisferio == "N":
    if periodo == 1:
        print("Invierno")
    elif periodo == 2:
        print("Primavera")
    elif periodo == 3:
        print("Verano")
    else:
        print("Otoño")
elif hemisferio == "S":
    if periodo == 1:
        print("Verano")
    elif periodo == 2:
        print("Otoño")
    elif periodo == 3:
        print("Invierno")
    else:
        print("Primavera")
else:
    print("Hemisferio inválido. Debe ingresar N o S")
