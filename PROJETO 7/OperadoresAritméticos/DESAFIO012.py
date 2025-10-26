#FAÇA UM ALGORITMO QUE LEIA O PREÇO DE UM PRODUTO E MOSTRE SEU NOVO PREÇO, COM 5% DE DESCONTO

#COM VARIAVEL DE CALCULO

preco_produto = (int(input("Digite o preço do produto: ")))
print("O preço do produto R${:.2f}".format(preco_produto))
desconto = preco_produto - (preco_produto * 5 / 100)
print("O preço de desconto do produto é de R${:.2f}".format(desconto))

#SEM VARIAVEL DE CALCULO

print("O preço de desconto do produto é de R${:.2f}".format(preco_produto - (preco_produto * 5 / 100)))