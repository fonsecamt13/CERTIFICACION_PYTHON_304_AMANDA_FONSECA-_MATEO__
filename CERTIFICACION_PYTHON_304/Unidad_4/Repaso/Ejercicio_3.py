def repartir(total, texto):
    try:
        return total / int(texto)
    except ValueError as error:
        print(f"Escribe un entero ((error))")
    except ZeroDivisionError:
        print("Debe haber al menos una persona")
    return None
for entrada in ("5", "0", "5.5"):
    print(repartir (20, entrada))