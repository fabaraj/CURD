import json
datos={}
def cargar_desde_archivo():
    global datos
    try:
        with open("datos.json", "r") as archivo:
            datos=json.load(archivo)
        print("Datos cargados desde archivo")
    except FileNotFoundError:
        datos={}
        print("No se encontró archivo, iniciando con datos vacios.")

#Función para guardar datos en el archivo json
def guardar_desde_archivo():
    with open("datos.json", "w") as archivo:
        json.dump(datos, archivo, indent=4)
cargar_desde_archivo()