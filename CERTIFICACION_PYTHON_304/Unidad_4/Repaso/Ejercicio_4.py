def convertir_a_metros(texto):
    try:
        centimetros = float(texto)
    except ValueError:
        print("Medida inválida")
    else:
        metros = centimetros / 100
        print(f"Metros: (metros)")

convertir_a_metros("250")
convertir_a_metros("dos")