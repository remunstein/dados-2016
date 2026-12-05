#1)Crie um programa em Python que solicite ao usuário que digite 
#uma temperatura em graus Celsius.
# O programa deverá validar os dados digitados e apresentar 
# mensagens diferentes conforme as condições abaixo.
# Tratamento das exceptions
#O programa deve aceitar apenas números inteiros.
# Se o usuário digitar uma temperatura menor que -50, deverá 
# apresentar um erro.
# Se o usuário digitar uma temperatura maior que 60, deverá 
# apresentar um erro.
#Se o usuário digitar letras ou caracteres inválidos, deverá 
# apresentar uma mensagem informando que  somente números são 
# permitidos.
#Se a temperatura estiver entre -50 e 60, deverá exibir: 
# "Temperatura válida!".
#Utilize raise para lançar uma exceção quando a temperatura 
# estiver fora dos limites permitidos.
#Utilize try/except para tratar os erros.


try:
    temperatura = int(input("Qual é a temperatura?"))
    if temperatura <-50:
        raise ValueError("Temperatura abaixo do limite!")
    elif temperatura >60:
        raise ValueError("Temperatura acima do limite!")
    else:
        print("Temperatura válida!")
except ValueError as erro:
        print("ERRO. Somente números são permitidos!")


#2)Crie um programa em Python que permita cadastrar alguns produtos e suas respectivas quantidades em estoque.
#O programa deverá:
#Solicitar o nome dos produtos.
#Armazenar os nomes em uma lista chamada produtos.
#Solicitar a quantidade em estoque de cada produto.
#Armazenar as quantidades em uma lista chamada quantidades.
#Utilizar try e except para tratar entradas inválidas.
#Utilizar raise para gerar erros personalizados quando:
#A quantidade informada for negativa.
#A quantidade informada for maior que 1000.
#O nome do produto estiver vazio.
#Exibir todos os produtos e suas respectivas quantidades.
#Calcular e exibir o total de produtos em estoque.
#Para sair do programa perguntar ao usuário se deseja cadastrar um novo produto

produtos = []
quantidade = []
resposta = "S"
while resposta == "S":
    try:
        nome_produto = (input("Digite o produto que deseja cadastrar:")).strip()
        if nome_produto == "":
            raise ValueError("O nome do produto está vazio.")
        quantidade_produto = int(input("Digite a quantidade do produto:"))
        if quantidade_produto < 0:
            raise ValueError("A quantidade não pode ser negativa.")
        elif quantidade_produto > 1000:
            raise ValueError("A quantidade excede o limite!")
        produtos.append(nome_produto)
        quantidade.append(quantidade_produto)
        print("Produto cadastrado com sucesso!!!")
    except ValueError:
        print("ERRO!!!")
    resposta = input("Deseja continuar cadastrando produtos? (S/N)").upper()

print("\nProdutos cadastrados:")
total = 0 
for i in range(len(produtos)):
    print(produtos[i], "-", quantidade[i])
    total = total + quantidade[i]
print(f"Quantidade de produtos em estoque: {total}")