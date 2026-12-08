texto = input("Divisor de 12:")
try:
    print(12 / int(texto))
except ValueError:
    print("Escribe un entero")
except ZeroDivisionError:
    print("No se puede dividir entre cero")