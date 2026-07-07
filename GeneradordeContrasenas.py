import random
Contrasena="+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
Longitud= int(input("ingresa la longitud de tu contrasena:"))
Almacen= ""
for i in range(Longitud):
    Almacen= random.choice(Contrasena)+Almacen
print("Su contrasena generada es:",Almacen)
