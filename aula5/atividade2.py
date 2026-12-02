#Leia a idade de uma determinada quantidade de pessoas que também 
# deverá ser informada pelo usuário e diga no final quantos são 
# de maior e menor idade.

quantidade_pessoas = int(input("Quantidade de pessoas cadastradas: "))
menor_idade = 0
maior_idade = 0

for i in range(quantidade_pessoas):
    idade = int (input("Digite a idade: "))
    if idade >=18:
        maior_idade = maior_idade + 1
    else:
        menor_idade = menor_idade + 1
print(f"Quantos são maior de idade: {maior_idade}")
print(f"Quantos são menor de idade: {menor_idade}")





             