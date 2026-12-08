#EJERCICIO CON X CREAR UN ARCHIVO NUEVO, SI EL ARCHIVO 
# YA EXISTE SE GENERA UN ERROR
try:
    with open("asistentes.txt", "x", encoding="utf-8") as archivo:
        archivo.write("Hola queridos alumnos del 306\n")
        archivo.write("Es un placer programar con ustedes\n")
    print("Archivo creado")
except FileExistsError:
    print("El archivo ya existe")
