lista_invitados = []

def agregar_invitado(nombre):
    if nombre in lista_invitados:
        print("El invitado ya está en la lista")
        return

    lista_invitados[:] = lista_invitados + [nombre]
    print(nombre, "agregado")

def mostrar_lista():
    if not lista_invitados:
        print("La lista está vacía")
        return

    print("Lista de invitados:")
    for invitado in lista_invitados:
        print("-", invitado)

def eliminar_invitado(nombre):
    if nombre not in lista_invitados:
        print(nombre, "no está en la lista")
        return

    nueva_lista = []
    for invitado in lista_invitados:
        if invitado != nombre:
            nueva_lista = nueva_lista + [invitado]

    lista_invitados[:] = nueva_lista
    print(nombre, "eliminado")

def mostrar_menu():
    print("\n1. Agregar invitado")
    print("2. Ver lista")
    print("3. Eliminar invitado")
    print("4. Salir")

def ejecutar_gestor():
    while True:
        mostrar_menu()
        opcion = input("Elige una opción (1-4): ")

        if opcion == "1":
            nombre = input("Nombre del invitado: ")
            if nombre:
                agregar_invitado(nombre)
            else:
                print("Nombre vacío")

        elif opcion == "2":
            mostrar_lista()

        elif opcion == "3":
            nombre = input("Nombre a eliminar: ")
            if nombre:
                eliminar_invitado(nombre)
            else:
                print("Nombre vacío")

        elif opcion == "4":
            print("Saliendo...")
            break

        else:
            print("Opción no válida")

ejecutar_gestor()