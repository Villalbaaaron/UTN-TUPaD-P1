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
