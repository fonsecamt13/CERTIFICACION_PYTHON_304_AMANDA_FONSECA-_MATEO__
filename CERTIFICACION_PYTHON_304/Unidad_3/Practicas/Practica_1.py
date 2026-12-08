def crear_archivo():
    nombre = input("Escribe tu nombre:")
    grupo = input("Escribe tu grupo:")
    promedio = input("Escribe tu promedio:")
try:
    with open("Datos.txt", "x", encoding="utf-8") as archivo:
        archivo.write("nombre:Amanda\n")
        archivo.write("grupo:304\n")
        archivo.write("promedio:9.2\n")
    print("Archivo creado")
except FileExistsError:
    print("El archivo ya existe")
def leer_archivo():
    archivo=open("Datos.txt", "r")
    contenido=archivo.read()
    archivo.close()

    print(contenido)

    print("datos guardados")
    print(contenido)
print("1.crear archivo")
print("2.crear archivo")
opcion=int(input("introduce tu opinian(1/2)"))
if opcion==1:
    crear_archivo()
else:
    leer_archivo()