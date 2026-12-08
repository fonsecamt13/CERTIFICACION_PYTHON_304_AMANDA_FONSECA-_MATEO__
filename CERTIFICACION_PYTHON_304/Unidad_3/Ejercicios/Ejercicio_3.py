#DEFINIR TEXTO BASE CON {}
plantilla ="{}|subtotal|{:.2f}"
cliente ="Amanda"
subtotal = 300.60
expresion = plantilla.format(cliente,subtotal)
print(expresion)