class DronVigilancia:
	def __init__(self, nombre, modelo):
		self.nombre = nombre
		self.modelo = modelo
		self.bateria = 100
		self.estado_vuelo = "En Tierra"

	def despegar(self):
		if self.estado_vuelo == "En Vuelo":
			return "[ERROR: El dron ya se encuentra en vuelo]."

		if self.bateria < 25:
			return "[ERROR: Bateria insuficiente para despegar (minimo 25%)]."

		self.estado_vuelo = "En Vuelo"
		return "Despegue exitoso! El dron ahora esta en el aire."

	def patrullar(self):
		if self.estado_vuelo != "En Vuelo":
			return "[ERROR: El dron no puede patrullar si aun esta en tierra]."

		self.bateria = self.bateria - 30
		if self.bateria < 0:
			self.bateria = 0

		mensaje = "Patrullaje completado. Consumo: 30%. Bateria restante: " + str(self.bateria) + "%."

		if self.bateria < 10:
			self.estado_vuelo = "En Tierra"
			mensaje += " Nivel critico detectado. Aterrizaje automatico activado."

		return mensaje

	def recargar(self):
		if self.estado_vuelo != "En Tierra":
			return "[ERROR: No se puede recargar mientras el dron esta en vuelo]."

		self.bateria = 100
		return "Recarga completada. Bateria al 100%."

	def reporte(self):
		texto = "--- ESTADO ACTUAL: " + self.nombre + " [" + self.modelo + "] ---\n"
		texto = texto + "Bateria: " + str(self.bateria) + "% | Estado: " + self.estado_vuelo
		return texto

print(">>> INICIANDO SISTEMA SKYWATCH <<<")
nombre = input("Ingrese nombre del dron: ")
modelo = input("Ingrese modelo del dron: ")

dron = DronVigilancia(nombre, modelo)

while True:
	print()
	print(dron.reporte())
	print()

	opcion = input("Que accion desea realizar? (1. Despegar / 2. Patrullar / 3. Recargar / 4. Salir): ")

	if opcion == "1":
		print(dron.despegar())
	elif opcion == "2":
		print(dron.patrullar())
	elif opcion == "3":
		print(dron.recargar())
	elif opcion == "4":
		print("Apagando el sistema SKYWATCH. Hasta luego.")
		break
	else:
		print("[ERROR: Opcion invalida. Intente nuevamente].")