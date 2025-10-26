#FAÇA UM PROGRAMA QUE LEIA UM NÚMERO INTEIRO E MOSTRE NA TELA O SEU SUCESSOR E SEU ANTECESSOR

#com declaração de variavel

n1 = int(input("Digite um número: "))
suc = n1 + 1 #variavel
ant = n1 - 1 #variavel
print("o sucessor do número {} é {} e o antecessor do número {} é {}".format(n1,suc,n1,ant))

#sem variavel

print("o sucessor do número {} é {} e o antecessor do  número {} é {}".format(n1,n1+1,n1,n1-1))