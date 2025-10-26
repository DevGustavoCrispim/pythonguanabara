import emoji

frase = "Curso em Video Python"
frase1 = "   Aprenda Python  "
fatiamento1 = frase[9:13]
fatiamento2 = frase[9:21]
fatiamento3 = frase[9:21:2]
fatiamento4 = frase[:5]
fatiamento5 = frase[15:]
fatiamento6 = frase[9::3]
print(frase)

#Localização
print("Localização", emoji.emojize(":backhand_index_pointing_down::light_skin_tone:"))
print(" ")
print("Primeira manipulaçãO: {}".format(fatiamento1))
print("Segunda manipulação: {}".format(fatiamento2))
print("Terceira manipulação: {}".format(fatiamento3))
print("Quarta manipulação: {}".format(fatiamento4))
print("Quinta manipulação: {}".format(fatiamento5))
print("Sexta manipulação: {}".format(fatiamento6))
print("Tem essa palavra na frase?", frase.find("Gustavo")) # 0 - Sim ,-1 - Não
print("Tem essa palavra na frase?", "Curso" in frase)#True - Sim, False - Não
print("=======")
#Quantidade
print("Quantidade", emoji.emojize(":backhand_index_pointing_down::light_skin_tone:"))
print(" ")
print("Tem {} caracteres nessa frase.".format(len(frase)))
letras = str(input("Digite uma letra que tenha na frase: "))
print("Nessa frase a letra `{}´ aparece `{}´ vez.".format(letras,frase.count(letras)))
periodo1 = int(input("Digite um periodo inicial: "))
periodo2 = int(input("Digite um periodo final: "))
print("Nessa frase a letra `{}´ aparece `{}´ vez no periodo estabelecido.".format(letras, frase.count(letras,periodo1,periodo2)))
palavra = str(input("Digite palavra ou algum grupo de letras que esteja dentro da fase acima: "))
print("Nessa frase a palavra ou letras `{}´ apareceu {} vez.".format(palavra,frase.find(palavra)))
print("=======")
#Transformação
print("Transformação", emoji.emojize(":backhand_index_pointing_down::light_skin_tone:"))
print(" ")
print(frase.replace('Python','Android'))
print(frase.upper())
print(frase.lower())
print(frase.capitalize())
print(frase.title())
print(frase1.strip())
print(frase1.rstrip())
print(frase1.lstrip())

#Divisao
print("Divisão", emoji.emojize(":backhand_index_pointing_down::light_skin_tone:"))
print(frase.split())

#Junção
print("Junção", emoji.emojize(":backhand_index_pointing_down::light_skin_tone:"))
print('-'.join(frase))
