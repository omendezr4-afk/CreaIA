#Ejercicio practico
#Modelando la teinda completa
#Instruccion: El gerente necesita que la computadora entienda tres conceptos nuevos que antes no conocia en la sucursal:
#1. Un "Cajero"
#2 Un "Inventario"
#3 Un "VehiculoReparto"
#Paso1: Tu tarea es crear el "Plano Arquitectonico" (Clase) de cada uno usando la palabra pass.
#Paso2: Fabrica dos objetos reales a partir de la clase Cajero. Imprimelos en pantalla.
#Paso3: Una tienda normalmente tiene un solo registro central. Fabrica un (1) solo objeto de la clase Inventario y guardalo en la variable inventario_principal. Imprimelo en pantalla.
#Paso4: Finalmente, fabrica una flota entera de tres vehiculos

#Paso1
# class Cajero:
#     pass

# class Inventario:
#     pass

# class VehiculoReparto:
#     pass

# #Paso2
# cajero1 = Cajero()
# cajero2 = Cajero()
# print(cajero1)
# print(cajero2)

# #Paso3
# inventario_principal = Inventario()
# print(inventario_principal)

# #Paso4
# vehiculo1 = VehiculoReparto()
# vehiculo2 = VehiculoReparto()
# vehiculo3 = VehiculoReparto()
# print(vehiculo1)
# print(vehiculo2)
# print(vehiculo3)

# Ejercicio práctico 2
# Vamos a comprobar que la computadora realmente obedece el nuevo paradigma. Vamos a crear facturas a partir de un mismo molde y le pediremos a Python que nos demuestre, con pruebas físicas de la memoria, que cada factura es un documento único e irrepetible.
# Instrucción:
# 1. Crea una clase llamada FacturaEmitida usando pass.
# 2. Crea una segunda clase llamada TerminalDePago usando pass.
# 3. Fabrica dos objetos de la clase FacturaEmitida y guárdalos en las variables factura_001 y factura_002.
# 4. Fabrica un objeto de la clase TerminalDePago llamado terminal_principal.
# 5. Usa la función type() dentro de un print() para que Python te diga qué tipo de molde se usó para fabricar terminal_principal,
# 6. Usa la función id() para imprimir el número de cédula (dirección de memoria) de factura 001 y luego el de factura 802.
# 7. Evaluar si el id de factura_001 es igual al id de factura_002. e imprimir el resutlado.

# Paso 1:
class FacturaEmitida:
    pass

# Paso 2:
class TerminalDePago:
    pass

# Paso 3:
factura_001 = FacturaEmitida()
factura_002 = FacturaEmitida()

# Paso 4:
terminal_principal = TerminalDePago()

# Paso 5:
print(type(terminal_principal))

# Paso 6:
print(id(factura_001))
print(id(factura_002))

# Paso 7:
print(id(factura_001) == id(factura_002))