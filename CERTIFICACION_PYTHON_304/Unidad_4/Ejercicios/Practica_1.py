def convertir(minutos):
    horas = minutos // 60
    resto = minutos % 60
    return horas, resto

try:
    minutos = int(input("minutos: "))
    horas, resto = convertir(minutos)
except ValueError:
    print("escribe solo minutos: ")
else:    
    print(f"{minutos} minutos son {horas} horas Y {resto} minutos")
finally:
    print("Fin del programa")