nome = str(input("Digite o seu nome completo: ")).strip()#strip - elimina os espaços
print(nome)
print("Nome com todas as letras maiúsculas:",nome.upper())
print("Nome com todas as letras minusculas:",nome.lower())
print("Quantidade de caracteres sem espaços",len(nome)-nome.count(' '))#len contrará quantos caracteres tem e o "-nome.count(' ')" elimanará as contagens dos espaços
print("Primeiro nome digitado: ",nome.find(' '))#pegando apenas o primeiro o que vier depois do primeiro espaço, já não mais contado
separa = nome.split()
print(separa)
print("Seu primeiro nome é {} tem {} letras.".format(separa[0], len(separa[0])))
