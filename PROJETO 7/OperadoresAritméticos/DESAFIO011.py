#FAÇA UM PROGRAMA QUE LEIA A LARGURA E A ALTURA DE UMA PAREDE EM METROS, CALCULE A SUA ÁREA E A QUANTIDADE DE TINTA NECESSÁRIA PARA PINTA-LÁ, SABENDO QUE CADA LITRO DE TINTA PINTA UMA AREA DE 2M²
largura = float(input("Digite a largura da parede: "))
altura = float(input("Digite a altura da parede: "))
area = (largura * altura)
print(area)
litro_tinta = 2
qtd_tinta = area / litro_tinta
print("Essa sera a quantidade de tinta que precisará: {:2} litros".format(qtd_tinta))