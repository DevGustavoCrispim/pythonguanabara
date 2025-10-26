#FAÇA UM ALGORITMO QUE LEIA O SALÁRIO DE UM FUNCIONÁRIO E MOSTRE SEU NOVO SALÁRIO, COM 15% DE AUMENTO

sal_fun = int(input("Digite o salário do funcionário: "))
print("O salario do funcionário atualmente R${:.2f}".format(sal_fun))
aum = sal_fun + (sal_fun * 15 / 100) #formato de calculo
print("Com o aumento de 15% de desconto passa a ser R${:.2f}".format(aum))

print("Com o aumento de 15% de desconto, passa a ser R${:.2f}".format(sal_fun + (sal_fun * 15 / 100)))
