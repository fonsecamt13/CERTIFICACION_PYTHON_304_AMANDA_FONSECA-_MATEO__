#SOLICITAMOS EL DATOS CLIENTE 
cliente = input("Nombre:").strip
#SOLICITAMOS EL DATO CANTIDAD
cantidad = int(input("Cantidad:"))
#SOLICITAMOS EL DATO PRESIO 
precio = float(input("Precio por unidad:"))
#CALCULAR EL SUBTOTAL
subtotal = precio*cantidad
#MOSTRAMOS EL SUBTOTAL 
print(f"{cliente}|subtotal|{subtotal:.2f}")