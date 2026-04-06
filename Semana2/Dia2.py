# print("_"*50)
# print("\nBienvenido al cine del barrio")
# print("_"*50)

# edad = int(input("Ingrese su edad: "))

# if edad >= 18:
#     boleto = input("tiene boleto (si/no): ").lower()
#     if boleto == "si":
#         print ("Puede ingresar a la sala")
#     else:
#         print ("Debe de comprar boleto")
# else:
#     print("No cumple con la mayoría de edad")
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