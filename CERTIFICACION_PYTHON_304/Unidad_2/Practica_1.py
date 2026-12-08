def sumar_calificaciones(*calificaciones):
    return sum(calificaciones)

def calcular_promedio(*calificaciones): 
    return sum(calificaciones) / 4 
Calificacion_1 = float(input("Calificacion_1: "))
Calificacion_2 = float(input("Calificacion_2: "))
Calificacion_3 = float(input("Calificacion_3: "))
Calificacion_4 = float(input("Calificacion_4: "))

print(calcular_promedio(Calificacion_1,Calificacion_2,Calificacion_3,Calificacion_4))