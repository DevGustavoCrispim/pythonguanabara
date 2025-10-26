numero = str(input("Digite milhar de numero: "))
print(numero)
print("Unidade -",numero[3])
print("Dezena -",numero[2])
print("Centena -",numero[1])
print("Milhar -",numero[0])
print(" ")
numero1 = int(input("Digite milhar de numero: "))
print(numero1)
u = numero1 // 1 % 10
d = numero1 // 10 % 10
c = numero1 // 100 % 10
m = numero1 // 1000 % 10
print("Unidade: {}".format(u))
print("Dezena: {}".format(d))
print("Centena: {}".format(c))
print("Milhar: {}".format(m))

