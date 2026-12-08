#PRACTICA2-MOSTRAR DATOS 
archivo=open("Datos.txt", "r")
contenido=archivo.read()
archivo.close()

print(contenido)
