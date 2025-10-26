palavra4 = str(input("Digite uma palavra que tenha na frase em letra minuscula: "))

print(palavra4)
print("Existe essa palavra {} na frase?".format(palavra4),frase.lower().find(palavra4))#mesmo que a palavra tem a letra maiuscula ele ira procura
print(" ")
