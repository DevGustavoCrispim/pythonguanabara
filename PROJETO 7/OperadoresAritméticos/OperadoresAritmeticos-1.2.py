#Resposta sem a declaração de variavel de soma!
n1 = int(input("Digite um valor: "))
n2 = int(input("Digite outro valor: "))
print("A soma vale {}.".format(n1+n2)) #Resultado
print('======')
#Resposta com a declaração variável de soma!
soma = (n1+n2) #Declarado a variável!
print("A soma vale {}.".format(soma))
print('======')
#Com a vários operadores aritméticos
a = n1 + n2 #a = adição
s = n1 - n2 #s = subtração
m = n1 * n2 #m = multiplicação
d = n1 / n2 #d = divisão
p = n1 ** n2 #p = potencia
di = n1 // n2 #di = divisão inteira
rd = n1 % n2 #rd = resto da divisão
print("Segue os valores dos calculos. A soma {}, a subtração {}, a multiplicação {}.".format(a,s,m), end="!!!")#o END não quebrará a linha de print, deixando somente uma linha.
print("E a divisão {:.4f}, a potencia {}, a divisão inteira {} e o resto da divisão {}.".format(d,p,di,rd))
