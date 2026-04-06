# class Empleado:
#     pass

# empleado_1 = Empleado()
# empleado_2 = Empleado()
# empleado_3 = Empleado()

# empleado_1.nombre = "Diego"
# empleado_1.cargo = "Gerente"
# empleado_1.salario = 5500

# empleado_2.nombre = "Carlos"
# empleado_2.cargo = "Cajero"
# empleado_2.salario = 3200

# empleado_3.nombre = "Roberto"
# empleado_3.cargo = "Bodeguero"
# empleado_3.salario = 2800

# print(f"{empleado_1.nombre} trabaja en la tienda como {empleado_1.cargo}, teniendo un salario de Q{empleado_1.salario}")
# print(f"{empleado_2.nombre} trabaja en la tienda como {empleado_2.cargo}, teniendo un salario de Q{empleado_2.salario}")
# print(f"{empleado_3.nombre} trabaja en la tienda como {empleado_3.cargo}, teniendo un salario de Q{empleado_3.salario}")

# class Caja_registradora:
#     def mostrar_dinero_actual(self):
#         print(f"Dinero actual en la caja: Q{self.dinero_actual}")

#     def procesar_venta(self):
#         self.dinero_actual += 500
#         print("Venta procesada. Se añadieron Q500.")

# caja = Caja_registradora()

# caja.dinero_actual = 1000

# caja.mostrar_dinero_actual()
# caja.procesar_venta()
# caja.mostrar_dinero_actual()


# class TarjetaVIP:
#     def mostrar_puntos(self):
#         print(f"Sus puntos acumulados son: {self.puntos}")

#     def sumar_puntos(self):
#         self.puntos += 50
#         print("Se han sumado 50 puntos por su compra")


# tarjeta_carlos = TarjetaVIP()

# tarjeta_carlos.puntos = 100

# tarjeta_carlos.mostrar_puntos()
# tarjeta_carlos.sumar_puntos()
# tarjeta_carlos.mostrar_puntos()

class AgenteSeguridad:
    def evaluar_entrada(self):
        nivel_puerta = int(input("Ingrese el nivel de la puerta (1-5): "))
        if self.nivel_puerta >= nivel_puerta:
            print(f"Acceso permitido para {self.nombre}. Bienvenido.")
        else:
            print("Acceso denegado.")

guardia_turno = AgenteSeguridad()
guardia_turno.nombre = "Jahir"
guardia_turno.nivel_puerta = 3

guardia_turno.evaluar_entrada()