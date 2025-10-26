#ESCREVA UM PROGRAMA QUE LEIA UM VALOR EM METROS E O EXIBA CONVERTIDO EM CENTIMETROS E MILIMETROS.

metros = int(input("Digite o valor de metros medido: "))
centimetros = metros * 100
milimetros = metros * 1000
print("O valor de {} metros fica {} centimetros. ".format(metros,centimetros),end="")
print("O valor de {} metros fica {} milimetros ".format(metros,milimetros))
print("--------")
print("O valor de {} metros fica {} centimetros. ".format(metros, metros * 100),end="")
print("O valor de {} metros fica {} milimetros ".format(metros, metros * 1000))