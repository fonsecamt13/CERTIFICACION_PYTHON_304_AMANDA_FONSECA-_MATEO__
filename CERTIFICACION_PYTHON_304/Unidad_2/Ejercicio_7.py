def calcular(precio1, precio2, precio3):
    subtotal = precio1 + precio2 + precio3
    return subtotal
def calcular_iva(subtotal):
    iva = subtotal * 0.16
    return iva
def ventatotal(subtotal, iva):
    total = subtotal + iva
    return total

subtotal = calcular(100, 200, 300)
iva = calcular_iva(subtotal)
total = ventatotal(subtotal, iva)

print("VENTA SIN IVA: $", subtotal)
print("IVA (16%): $", iva)
print("VENTA TOTAL MAS EL IVA: $", total)