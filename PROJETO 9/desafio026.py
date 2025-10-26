nome = str(input("Digite o nome completo: "))
print(" ")
print(nome)
print(" ")
print("Quantas vezes aparece a letra A?",nome.count('a'))
primeiro_nome = nome.split()[0]
posicao_primeira = nome.find('a')
print("Em que posição aparece primeiro a letra A? {}".format(posicao_primeira))
posicao_ultima = nome.rfind('a')
print("Em que posição aparece a ultima letra A? {}".format(posicao_ultima))

