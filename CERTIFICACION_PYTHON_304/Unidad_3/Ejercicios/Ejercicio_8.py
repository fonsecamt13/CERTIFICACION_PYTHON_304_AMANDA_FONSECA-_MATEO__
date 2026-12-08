"""Eliminar un archivo y avisa si el archivo existe"""
import os
try:
    #Buscar el archivo en carpeta de trabajo e intentar eliminarlo
    #he intentar eliminarlo
        os.remove("borrardor.txt")
except FileExistsError:
    print("El archivo ya no existe")
    #Si python no encuentra el archivo, muestra este mensaje