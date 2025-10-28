from data import datos, guardar_desde_archivo
def crear():
    cedula=input("Ingrese su cedula: ")
    if cedula in datos:
        print("La cedula ya existe")
    else:
        nombre=input("Ingrese el nombre: ")
        telefono=input("Ingrese el telefono: ")
        email=input("Ingrese el email: ")
        datos[cedula]={"nombre":nombre, "telefono":telefono, "email":email}
        guardar_desde_archivo()
        print("Registro creado exitosamente")

def leer():
    cedula=input("Ingrese la cedula. (Dejar vacio para ver todos los registros): ")
    if cedula:
        if cedula in datos:
            print(f"Cédula: {cedula}")
            for clave, valor in datos[cedula].items():
                print(f"{clave.capitalize()}:{valor}")
        else:
            print("No se encontro un registro en esa cédula")
    else:
        print("Todos los registros")
        for c, info in datos.items():
            print(f"\nCédula: {c}")
            for clave, valor in info.items():
                print(f"{clave.capitalize()}:{valor}")
            print("-"*20)

def actualizar():
    cedula=input("Ingrese la cedula del registro a actualizar: ")
    if cedula in datos:
        print("Deje vacio el campo que no desea modificar")
        nombre=input("Ingrese el nombre: ")
        telefono=input("Ingrese el telefono: ")
        email=input("Ingrese el email: ")
        if nombre:
            datos[cedula]["nombre"]=nombre
            if telefono:
                datos[cedula]["telefono"]=telefono
            if email:
                datos[cedula]["email"]=email
                guardar_desde_archivo()
                print("Registro actualizado...")
        else:
            print("No se encontro un registro en esa cédula")

def eliminar():
    cedula=input("Ingrese la cedula del registro a eliminar: ")
    if cedula in datos:
        confirmar=input("Seguro que desea eliminar el registro con cédula {cedula}? s/n:")
        if confirmar.lower()=="s":
            del datos[cedula]
            guardar_desde_archivo()
            print("Registro eliminado...")
        else:
            print("Eliminación cancelada")
    else:
        print("No se encontro un registro en esa cédula")