#Faça um programa para que leia a idade e o nome de um jogador de futebol.
#Categorias:
#De 10-17: categorias de base
#18-40: profissional
#acima de 40: master
#abaixo de 10: escolinha
#A resposta deverá ser conforme exemplo abaixo:
#Entrada:
#nome: João
#idade: 30
#Categoria: Profissional

nome = input("Digite o nome do jogador: ")
idade = int(input("Digite a idade: "))
if idade >10:
    print("categoria de base") 
elif idade <=17:
    print("categoria de base")
elif idade <=40:
    