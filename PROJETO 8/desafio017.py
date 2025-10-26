from math import pow,floor,sqrt

ca = float(input("Digite o valor da cateto oposto: "))#valor do cateto oposto
co = float(input("Digite o valor do cateto adjacente: "))#valor do cateto adjacente

soma_quadrado_ca = pow(ca, 2)#valor do cateto oposto elevado a dois
soma_quadrado_co = pow(co, 2)#valor do cateto adjacente elevado a três

print("Soma do Cateto Adjacente {}".format(floor(soma_quadrado_ca)))
print("Soma do Cateto Oposto".format(floor(soma_quadrado_co)))

soma_dos_quadrados = (soma_quadrado_ca + soma_quadrado_co)#somas das duas potências elevado a dois
print(floor(soma_dos_quadrados))

raiz_h = sqrt(soma_dos_quadrados)#raiz quadrada da soma dos quadrados
print("O valor da hipotenusa é {:.2f}".format(raiz_h))

