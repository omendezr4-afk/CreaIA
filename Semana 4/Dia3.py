class Cajero:
    def __init__(self, nombre, id_empleado):
        self.nombre = nombre
        self.id_empleado = id_empleado
        self.dinero_en_caja = 0

    def cobrar(self, precio):
        self.dinero_en_caja += precio
        print(f"{self.nombre} cobró Q{precio}")

    def mostrar_total(self):
        print(f"{self.nombre} (ID: {self.id_empleado}) tiene Q{self.dinero_en_caja} en caja")

# Crear cajeros
c1 = Cajero("Diego", "EMP001")
c2 = Cajero("Mario", "EMP002")

# Operaciones
print("Operaciones de Diego:")
c1.cobrar(15.50)
c1.cobrar(25.00)

print("\nOperaciones de Maria:")
c2.cobrar(50.00)

# Mostrar totales
c1.mostrar_total()
c2.mostrar_total()