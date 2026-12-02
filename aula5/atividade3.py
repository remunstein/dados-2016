#Fazer um algoritmo para que seja lida uma determinada quantidade 
# de números. O usuário deverá ser perguntado se deseja continuar 
# (S/s) caso outro caracter for digitado o programa será finalizado 
# somando o total dos números digitados e exibindo a média.


quantidade = 0
soma = 0
resposta = "s"

while resposta == "s":
    numero = int(input("Digite um número: "))
    soma = soma + numero
    quantidade += 1
    resposta = input("Deseja continuar? S/s: ").lower()
if quantidade>0:
    media = soma/quantidade
    print(f"Soma dos números é igual a {soma} ")
    print(f"Média dos números é igual a {media} ")
else:
    print(f"Nenhum número foi digitado! ")
