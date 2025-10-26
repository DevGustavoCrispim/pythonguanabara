import math
angulo = float(input("Digite o valor do ângulo que você deseja: "))
seno = math.sin(math.radians(angulo))
cosseno = math.cos(math.radians(angulo))
tangente = math.tan(math.radians(angulo))
print("O valor do angulo de seno é {:.2f}".format(seno))
print("O valor do angulo de cosseno é {:.2f}".format(cosseno))
print("O valor do angulo tangente é {:.2f}".format(tangente))