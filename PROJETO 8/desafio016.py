#faça um programa que leia um número real qualquer pelo teclado e mostre na tela a sua porção inteira

from math import floor

num = float(input("Digite um número real: "))
parte_inteira = floor(num)
print("O número {} tem a parte inteira {}.".format(num,parte_inteira))
