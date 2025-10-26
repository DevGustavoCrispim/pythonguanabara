frase = str(input("Digite uma frase: "))
print(frase)
print("")
print("Essa frase contém {} caracteres!".format(len(frase)))
print("")
#Fatiamento
print("Posicionamento")

posicaoi = int(input("Digite uma posição inicial: "))
posicaof = int(input("Digite uma posição final: "))

print(" ")

print("Posição inicial {}".format(posicaoi))
print("Posição final {}".format(posicaof))

print(" ")

print(frase[posicaoi:posicaof])#Posição incial = 0 e Posição final = 14
print(frase[posicaoi:])#Posição incial = 0, não declarei posição final, ele ira até o ultimo caracter
print(frase[:posicaof])#Não declarei posição inicial, Posição final = 14 ira pegar da posição 14 e ir até o primeiro caracter

print(" ")

retira = int(input("Digite de quantas casas deve ser retirada: "))

print(" ")

print(frase[posicaoi:posicaof:retira])#Posição incial = que sera declarada e Posição final = que sera declarada, retirar a o número que será declarada.
print(frase[:posicaof:retira])#Não declarei posição inicial, Posição final = que sera declarada, retirar a o número que será declarada.
print(frase[posicaoi::retira])#Posição incial = 0, não declarei posição final, retirar a o número que será declarada.
print(frase[::retira])##Não declarei posição inicial, não declarei posição final, então pegará do inicio até o final, retirar a o número que será declarada
print(" ")

print("Transformação")
palavra1 = str(input("Digite uma palavra para se colocada na frase: "))
palavra2 = str(input("Digite uma palavra que tem na frase para ser retirada: "))
print(frase.replace(palavra2,palavra1))#Troca de palavra.
print(" ")

palavra3 = str(input("Digite alguma palavra que está na frase: "))
print("A palavra está na frase?",palavra3 in frase)
print(" ")
print("A frase inteira em maiuscula:",frase.upper())
print("A frase inteira em miniscula:",frase.lower())
print(" ")

palavra4 = str(input("Digite uma palavra que tenha na frase em letra minuscula: "))

print(palavra4)
print("Existe essa palavra {} na frase?".format(palavra4),frase.lower().find(palavra4))#mesmo que a palavra tem a letra maiuscula ele ira procura
print(" ")

palavra5 = str(input("Digite uma palavra que tenha na frase em letra maiuscula: "))
print(palavra5)
print("Existe essa palavra {} na frase?".format(palavra5),frase.upper().find(palavra5))##mesmo que a palavra tem a letra miniscula ele ira procura

print(frase.split())

dividido = frase.split()
local1 = int(input("Digite uma posição: "))
local2 = int(input("Digite uma posição: "))
print(dividido[local1],[local2])