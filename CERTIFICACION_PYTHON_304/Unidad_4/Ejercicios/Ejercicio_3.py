texto=input("¿Cuantos boletos nececitas?")
try:
    cantidad=int(texto)
    print(f"Boletos solicitados:{cantidad}")
except ValueError:
    print(f"Escribe un numero entero")
print("Fin del registro")