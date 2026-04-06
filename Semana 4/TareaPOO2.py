class CajaRegistradora:

    def cobrar_producto(self):
        precio = float(input("Ingrese el precio del producto: "))
        self.dinero_acumulado += precio
        print(f"Cobro exitoso. Llevamos acumulado: Q{self.dinero_acumulado}")

    def imprimir_cierre_turno(self):
        print(f"Cajero encargado: {self.cajero_asignado}")
        print(f"Total recaudado en el día: Q{self.dinero_acumulado}")


caja_express = CajaRegistradora()

caja_express.cajero_asignado = "Jahir"
caja_express.dinero_acumulado = 0

caja_express.cobrar_producto()
caja_express.cobrar_producto()
caja_express.imprimir_cierre_turno()