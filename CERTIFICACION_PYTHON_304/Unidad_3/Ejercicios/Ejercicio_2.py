#guardar el texto"teclado"en la variable producto
producto = "Teclado"
#declaramos la variable precio y la asignamos 83.30
precio = 83.30
total = precio*3
descuento = 0.15
#mostramos el resultado en pntalla 
print(f"{producto}:${total:.2f}")
#mostramos el resultado en pantalla con f-string y con fformat
print("{}:${:.2f}".format(producto, total))
print("Descuento:",format(descuento,".0%"))
print("{}:${:.2f}".format(producto,des))