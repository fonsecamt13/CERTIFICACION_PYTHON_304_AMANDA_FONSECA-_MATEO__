"""Demuestra como crear, verificar y eliminar un archivo de prueba"""
import os 
from tempfile import TemporaryDirectory
#CREAR UNA CARPETA TEMPORAL QUE SE LIMPIA AL SALIR DEL BLOQUE WITH
with TemporaryDirectory() as carpeta :
#CONSTRUYE LA RUTA DE BORRADOR.txt DENTRO DE LA CARPETA TEMPARAL1 

    ruta=os.path.join(carpeta,"borrador.txt")
#EL MODO x CREA UN ARCHIVO NUEVO Y EVITA SOBRE ESCRIBIRLO
    with open(ruta,"x", encoding="utf-8") as archivo:
         archivo.write("Prueba de eliminacion")

    #EXIST() COMPRUEVA SISI LA RUTA EXISTE E ISFAILE() SI EL ARCHIVO EXISTE
    print("Existe", os.path.exists(ruta)) 
    print("Es archivo", os.path.isfile(ruta))
    
    #EL BLOQUEWITH OPEN() YA CERRO EL ARCHIVO AHORA SE PUEDE ELIMINAR 
    os.remove(ruta)
    print("Aun existe",os.path.exists(ruta))