class AireAcondicionado:
    def __init__(self):
        self.temperatura = 24

    def bajar_temperatura(self, grados):
        nueva_temperatura = self.temperatura - grados
        
        if nueva_temperatura < 16:
            print("Error: No se puede bajar a menos de 16 grados.")
        else:
            self.temperatura = nueva_temperatura
            print("Temperatura actual:", self.temperatura)

mi_aire = AireAcondicionado()
mi_aire.bajar_temperatura(10)
#mi_aire.bajar_temperatura(5)