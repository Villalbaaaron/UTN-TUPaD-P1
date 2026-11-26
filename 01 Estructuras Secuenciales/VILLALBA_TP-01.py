# Programación I - Trabajo práctico 1: Estructuras secuenciales

# Ejercicio 1 - Hola Mundo
print("¡Hola Mundo!")

# Ejercicio 2 - Saludo personalizado
nombre = input("Ingresá tu nombre: ")
print(f"¡Hola {nombre}!")

# Ejercicio 3 - Presentación con datos ingresados
nombre = input("Ingresá tu nombre: ")
apellido = input("Ingresá tu apellido: ")
edad = input("Ingresá tu edad: ")
residencia = input("Ingresá tu lugar de residencia: ")
print(f"Soy {nombre} {apellido}, tengo {edad} años y vivo en {residencia}")

# Ejercicio 4 - Área y perímetro de un círculo
PI = 3.14159
radio = float(input("Ingresá el radio del círculo: "))
area_circulo = PI * radio ** 2
perimetro_circulo = 2 * PI * radio
print(f"Área: {area_circulo:.2f}")
print(f"Perímetro: {perimetro_circulo:.2f}")

# Ejercicio 5 - De segundos a horas
segundos = int(input("Ingresá una cantidad de segundos: "))
horas = segundos / 3600
print(f"{segundos} segundos equivalen a {horas:.2f} horas")

# Ejercicio 6 - Tabla de multiplicar
numero = int(input("Ingresá un número entero: "))
print(f"{numero} x 0 = {numero * 0}")
print(f"{numero} x 1 = {numero * 1}")
print(f"{numero} x 2 = {numero * 2}")
print(f"{numero} x 3 = {numero * 3}")
print(f"{numero} x 4 = {numero * 4}")
print(f"{numero} x 5 = {numero * 5}")
print(f"{numero} x 6 = {numero * 6}")
print(f"{numero} x 7 = {numero * 7}")
print(f"{numero} x 8 = {numero * 8}")
print(f"{numero} x 9 = {numero * 9}")

# Ejercicio 7 - Operaciones con dos números
primer_numero = int(input("Ingresá el primer número (distinto de 0): "))
segundo_numero = int(input("Ingresá el segundo número (distinto de 0): "))
suma = primer_numero + segundo_numero
resta = primer_numero - segundo_numero
multiplicacion = primer_numero * segundo_numero
division = primer_numero / segundo_numero
print(f"Suma: {suma}")
print(f"Resta: {resta}")
print(f"Multiplicación: {multiplicacion}")
print(f"División: {division:.2f}")

# Ejercicio 8 - Índice de masa corporal
altura = float(input("Ingresá tu altura en metros: "))
peso = float(input("Ingresá tu peso en kilogramos: "))
imc = peso / altura ** 2
print(f"Tu índice de masa corporal es: {imc:.2f}")

# Ejercicio 9 - De Celsius a Fahrenheit
celsius = float(input("Ingresá la temperatura en grados Celsius: "))
fahrenheit = 9 / 5 * celsius + 32
print(f"{celsius} °C equivalen a {fahrenheit:.2f} °F")

# Ejercicio 10 - Promedio de tres números
numero_1 = float(input("Ingresá el primer número: "))
numero_2 = float(input("Ingresá el segundo número: "))
numero_3 = float(input("Ingresá el tercer número: "))
promedio = (numero_1 + numero_2 + numero_3) / 3
print(f"El promedio es: {promedio:.2f}")
