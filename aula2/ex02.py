#Entre com alguns dados de uma pessoa nome, email, peso e altura e imprima os dados em uma única linha.
nome = str(input("Digite seu nome: "))
email = input("Digite seu email: ")
peso = int(input("Digite seu peso: "))
altura = float(input("Digite seu altura: "))

print("O nome é %s, com email %s, seu peso é %d kg, e sua altura é %.2f" %(nome, email, peso, altura))

