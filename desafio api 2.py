"""explicacion del desafio
el desafio consiste en solicitar al usuario su nombre y la cantidad de
productos que desea comprar, luego usar un bucle para ingresar los
precios y calcular el total.
si el monto supera los 10.000, el programa debera aplicar un
descuento del 10% y mostar el precio final.
"""

MONTO=10_000
DESCUENTO=0.10

subtotal = 0
conteo_producto= 1
nombre_cliente = input("ingresar el nombre del cliente")
cantidad_productos = int(input("ingresar cantidad de productos"))

while conteo_producto <= cantidad_productos:
    precio_producto = int(input(f"Ingrese el precio del producto (conteo: {conteo_producto}): "))
    subtotal = subtotal + precio_producto


# esta variable controla el bucle.
    conteo_producto = conteo_producto + 1

if subtotal >= MONTO:
    total = subtotal * DESCUENTO
    print("usted ", nombre_cliente, "obtuvo un descuento del 10% de su compra de  ", cantidad_productos, "su total a pagar es: ", total)
else:
    total = subtotal
    print("usted ", nombre_cliente, "compro ", cantidad_productos, "su total es: ", total)












