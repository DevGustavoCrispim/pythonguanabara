#DESENVOLVA UM PROGRAMA QUE LEIA AS DUAS NOTAS DE UM ALUNO, CALCULE E MOSTRE A SUA MÉDIA

#Declarando variavel;

nome = str(input("Digite o nome do aluno: "))
nota1 = float(input("Digite a primeira nota do aluno: "))#declaração de variavel = somente para saber a nota do aluno
nota2 = float(input("Digite a segunda nota do aluno: "))#declaração de variavel = somente para saber a nota do aluno
media = float(nota1 + nota2) / 2 #declaração de variavel
print("A média do aluno {} é {}".format(nome,media))

#Sem declaração de variavel
print("A media do aluno {} é {}".format(nome,(nota1+nota2)/2))#montagem do calculo dentro do format