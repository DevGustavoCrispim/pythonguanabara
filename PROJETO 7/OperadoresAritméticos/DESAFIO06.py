#CRIE UM ALGORITMO QUE LEIA UM NÚMERO E MOSTRE O SEU DOBRO, TRIPLO E RAIZ QUADRADA
#Com a declaração de variável
n1 = int(input("Digite um número: "))
m = n1 * 2
t = n1 * 3
r = n1 ** (1/2)
print("O valor do dobro do número {} é {}.\nO triplo é {}.\nE a raiz quadrada é {:.2f}.".format(n1,m,t,r))
#Sem a declaração de variável
print("================")
print("O valor do dobro do número {} é {}.\nO triplo do é {}\nE a raiz quadrada é {:.2f}.".format(n1,n1*2,n1*3,n1**(1/2)))