print("_"*50)
print("\nInventario cajas de leche")
print("_"*50)

cajas = int(input("Ingrese el número de cajas disponibles: "))

if cajas >= 20:
    print ("\nInventario saludable.")
elif cajas > 0:
    print ("\nAlerta: Hacer pedido al proveedor.")
else:
    print ("\nUrgente: Producto agotado.")

