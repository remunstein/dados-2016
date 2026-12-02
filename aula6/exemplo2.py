nomes = ["Ana", "Roberto", "Carlos", "Sandro"]

procurar = input("Digite o nome a ser procurado: ")

#sempre que for trabalhar com lista deverá usar uma lista de repetição

for nome in nomes:
    if procurar == nome:
        print("Nome encontrado!")
        break
else:
    print("Nome não encontrado!")



    nomes = ["Ana", "Roberto", "Carlos", "Sandro"]

procurar = input("Digite o nome a ser procurado:")

for nome in nomes:
    if procurar.upper() == nome.upper():
        print("Nome encontrado!")
        break
else:
    print("nome não encontrado!")