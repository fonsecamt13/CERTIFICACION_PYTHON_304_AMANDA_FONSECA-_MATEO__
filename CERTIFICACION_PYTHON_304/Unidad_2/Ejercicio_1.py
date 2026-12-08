num = int(input("Ingresa un numero entre 1 y 10: "))

while num < 1 or num > 10:
    print("Error, debe ser entre 1 y 10")
    num = int(input("Ingresa un numero entre 1 y 10: "))

for i in range(1, 11):
    print(f"{num} x {i} = {num * i}")

