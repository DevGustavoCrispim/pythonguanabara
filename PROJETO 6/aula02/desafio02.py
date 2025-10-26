a = input("Digite algo: ")
print(type(a))
print("Tem número?",a.isnumeric())#numero - SOMENTE NÚMERO
print("Tem letra?",a.isalpha())#com alguma letra - SOMENTE LETRA
print("Tem espaço?",a.isspace())#tem espaço
print("Tem letra maiúscula?",a.isupper())#letra maiuscula - SOMENTE LETRA MAIUSCULA
print("Tem letra miniscula?",a.islower())#letra miniscula - SOMENTE LETRA MINISCULA
print("Tem letra com número?",a.isalnum())#letra e numero
print("Tem caracteres ASCII?",a.isascii())
