import math #biblioteca importada math = matematica
num = int(input("Digite um número: "))
raiz = math.sqrt(num) #sqrt - modulo desajado.
print("a raiz do número {} é {:.2f}".format(num, raiz)) #raiz quadrada do numero que será digitado.

#com a importação seletiva
from math import sqrt
num1 = int(input("Digite um número: "))
raiz1 = sqrt(num1)
print("A raiz quadrada do número {} é {:.2f}".format(num1,raiz1))

#com as importações seletivas
from math import sqrt,floor #SQRT - Raiz e FLOOR - arredondamento pra baixo
num2 = int(input("Digite um número: "))
raiz2 = sqrt(num2)
print("A raiz quadrada do número {} é {}.".format(num2,floor(raiz2)))

