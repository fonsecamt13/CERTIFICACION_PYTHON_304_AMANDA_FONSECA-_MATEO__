with open("asistentes.txt", "r", encoding="utf-8") as archivo:
   primera = archivo.readline()
     # LEE TODA LA PRIMERA LINEA.
    print("Primera linea:", repr(primera))
    # LEE TODO LO QUE QUEDA Y LO DEVUELVE EN UNA SOLA CADENA.
    resto = archivo.read()
    print("Texto restante:", repr(resto))
    # EL CURSOR YA ESTA AL FINAL DEL ARCHIVO.
    print("Lectura final:", repr(archivo.readline()))
    # REGRESA EL CURSOR AL INICIO PARA LEER OTRA VEZ.
    archivo.seek(0)
    # RECORRE LAS LINEAS UNA POR UNA.
    for linea in archivo:
        print(linea.rstrip("\n"))