nombre = input("Nombre del estudiante: ")
edad = int(input("Edad: "))
autorizacion = input("¿Tiene autorización del profesor? (si/no): ")
saldo = float(input("Saldo disponible: "))

precioA = 2500
precioB = 4000
precioC = 6000 

if edad >= 15 and autorizacion == "si":
    print("Acceso aprobado al laboratorio para", nombre)
    paquetesA = 0
    paquetesB = 0
    paquetesC = 0

    while saldo >= precioA: 
        print("\nOpciones de paquetes:")
        print("A: Q", precioA)
        print("B: Q", precioB)
        print("C: Q", precioC)

        decision = input("¿Qué paquete desea comprar? (A/B/C/no): ")

        if decision == "A":
            if saldo >= precioA:
                saldo = saldo - precioA
                paquetesA = paquetesA + 1
                print("Compra realizada del paquete A")
            else:
                print("Saldo insuficiente")
        elif decision == "B":
            if saldo >= precioB:
                saldo = saldo - precioB
                paquetesB = paquetesB + 1
                print("Compra realizada del paquete B")
            else:
                print("Saldo insuficiente")
        elif decision == "C":
            if saldo >= precioC:
                saldo = saldo - precioC
                paquetesC = paquetesC + 1
                print("Compra realizada del paquete C")
            else:
                print("Saldo insuficiente")
        elif decision == "no":
            break
        else:
            print("Opción inválida")

    print("\n--- Resumen ---")
    print("Estudiante:", nombre)
    print("Paquetes A comprados:", paquetesA)
    print("Paquetes B comprados:", paquetesB)
    print("Paquetes C comprados:", paquetesC)
    print("Saldo restante:", saldo)
else:
    print("Acceso denegado al laboratorio para", nombre)