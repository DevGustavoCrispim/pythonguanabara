nome = input("Qual é seu nome? ")
print("1ª Prazer em te conhecer {:20}!".format(nome))# 1ªMostrará o nome com 20 caracteres que será os espaços.
print('====')
print("2ª Prazer em te conhecer {:<20}!".format(nome))# 2ª Mostrará o nome com 20 caracteres que será os espaços a direita.
print('====')
print("3ª Prazer em te conhecer {:>20}!".format(nome))#3ª Mostrará o nome com 20 caracteres que será os espaços a esquerda.
print('====')
print("4ª Prazer em te conhecer {:^20}!".format(nome))#4ª Mostrará alinhado no centro.
print('====')
print("5ª Prazer em te conhecer {:=^20}!".format(nome))#5ª Mostrará alinhado o nome com sinal de igual.
print('====')
print("6ª Prazer em te conhecer {:=>20}!".format(nome))#6ª Mostrará alinhado o nome com sinal de igual à esquerda.
print('====')
print("7ª Prazer em te conhecer {:=<20}!".format(nome))#7ª Mostrará alinhado o nome com sinal de igual à direita.