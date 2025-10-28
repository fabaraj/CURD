from crud import crear, leer, actualizar, eliminar
def menu():
    while True:
        print("\n--- Menú ---")
        print("1. Crear registro")
        print("2. Leer registro")
        print("3. Actualizar registro")
        print("4. Eliminar registro")
        print("5. Salir")

        opcion=int(input("Ingrese una opción del 1-5: "))
        if opcion==1:
            crear()
        elif opcion==2:
            leer()
        elif opcion==3:
            actualizar()
        elif opcion==4:
            eliminar()
        elif opcion==5:
            print("Saliendo del programa")
            break
        else:
            print("Opción inválida. Intenta de nuevo")
menu()