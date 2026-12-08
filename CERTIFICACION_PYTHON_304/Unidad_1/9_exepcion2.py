try:
    numero1=float(input("Ingresar el primer numero:"))
    numero2=float(input("Ingresar el segundo numero:"))
    resultado=numero1/numero2
except ValueError:
    print("Solo introduce numeros")
except ZeroDivisionError:
    print("Division entre cero")
else:
    print("El resultado es ", resultado)
finally:
    print("Programa finalizado")