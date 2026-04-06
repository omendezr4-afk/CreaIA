# #funciones o metodos

# def saludar(nombre):
#     print(f"Hola {nombre}, ¿como estas?")

# def despedir(nombre):
#     print(f"Adios {nombre}, que tengas un buen dia")

# def menu():
#     print("1. Opcion 1")
#     print("2. Opcion 2")
#     print("3. Opcion 3")
#     print("4. Opcion 4")

#     opcion = input("Ingrese una opcion: ")
#     nombre = input("Ingrese su nombre: ")

#     while True :
#         match opcion:
#             case "1":
#                 saludar(nombre)
#             case "2":
#                 despedir(nombre)
#             case "3":
#                 print("Salir del programa")
#                 break
#             case 4:
#                 precio = float(input("Ingrese el precio del producto: "))
#                 precio_con_impuesto = calculo_impuesto(precio)
#                 print(f"El precio con impuesto es: {precio_con_impuesto}")
#             case _:
#                 print("Opcion no valida")

#         opcion = input("Ingrese una opcion: ")
#         nombre = input("Ingrese su nombre: ")

# menu()

# #parametros de una funcion

# def calculo_impuesto(precio):
#     impuesto = precio * 0.15
#     total = precio + impuesto
#     return total

# 1. función simple (sin parámetro ni retorno)
# Una pequeña tienda desea mostrar un mensaje de bienvenida cada vez que un cliente entra al sistema. Cree una función llamada mensaje bienvenida() que muestre el siguiente mensaje:
# Bienvenido al sistema de ventas
# Esperamos que tenga una excelente compra

# def mensaje_bienvenida():
#     print("Bienvenido al sistema de ventas")
#     print("Esperamos que tenga una excelente compra")

# mensaje_bienvenida()

# 2. función con parámetros
# Un sistema de gimnasio desea saludar a cada cliente por su nombre.
# Cree una función llamada saludar_cliente(nombre) que reciba el nombre del cliente como parámetro e imprima el siguiente mensaje:
# Hola Diego, bienvenido al gimnasio

# def saludar_cliente(nombre):
#     print(f"Hola {nombre}, bienvenido al gimnasio")

# nombre = input("Ingrese su nombre: ")

# saludar_cliente(nombre)

# 3. función con retorno
# Un supermercado desea calcular el precio final de una compra. Cree una función llamada calcular_total(precio, cantidad) que:
# Reciba el precio de un producto.
# Reciba la cantidad comprada.
# Calcule el total a pagar.
# Devuelva el resultado al programa principal.
# El programa debe mostrar el total final.

# def calcular_total(precio, cantidad):
#     total = precio * cantidad
#     return total

# precio = float(input("Ingrese el precio del producto: "))
# cantidad = int(input("Ingrese la cantidad comprada: "))

# total = calcular_total(precio, cantidad)
# print(f"El total a pagar es: {total}")

# 4. ejercicio integrador
# Una sala de videojuegos vende fichas para poder jugar en las máquinas. Cada ficha cuesta 500 colones.
# El sistema debe permitir que varios clientes compren fichas durante el día. El programa debe:
# 1. Mostrar un menú con las siguientes opciones:
    # 1- Comprar fichas
    # 2- Salir
# 2. Si el cliente desea comprar fichas:
# pedir el nombre del cliente
# pedir cuánto dinero tiene
# calcular cuántas fichas puede comprar
# calcular cuánto dinero le sobra
# 3. Reglas del sistema:
# si el cliente no tiene dinero suficiente para al menos una ficha, el sistema debe indicarlo
# si tiene suficiente dinero, se debe mostrar:
# Cantidad de fichas que puede comprar
# Dinero de vuelto
# 4. El programa debe repetirse usando un ciclo while hasta que el usuario elija salir.
# 5. El cálculo de fichas debe realizarse mediante una función con parámetros y retorno.

def calcular_fichas(dinero):
    precio_ficha = 500
    if dinero < precio_ficha:
        return 0, dinero
    else:
        cantidad_fichas = dinero // precio_ficha
        dinero_sobrante = dinero % precio_ficha
        return cantidad_fichas, dinero_sobrante
    
while True:
    print("1- Comprar fichas")
    print("2- Salir")
    opcion = input("Ingrese una opcion: ")

    if opcion == "1":
        nombre = input("Ingrese su nombre: ")
        dinero = float(input("Ingrese cuánto dinero tiene: "))
        fichas, vuelto = calcular_fichas(dinero)

        fichas = int(fichas)

        if fichas == 0:
            print(f"Lo siento {nombre}, no tienes suficiente dinero para comprar una ficha.")
        else:
            print(f"{nombre}, puedes comprar {fichas} fichas y te sobrará {vuelto} colones.")
    elif opcion == "2":
        print("Gracias por usar el sistema. ¡Hasta luego!")
        break
    else:
        print("Opción no válida. Por favor, ingrese una opción correcta.")