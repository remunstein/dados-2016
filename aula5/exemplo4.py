#EXEMPLO1

senha = ""
contador = 0

while senha != "123":
    senha = input("Digite a senha: ")
    print("Acesso Inválido!")
    
    contador += 1
    if contador == 3:
        print("Acesso Bloqueado!")
        break

else:
    print("Acesso Permitido!")

#EXEMPLO2

senha_correta="123"
tentativa=0

while tentativa < 3:
    senha = input("Digite a senha:")
    
    if senha == senha_correta:
        print("Acesso permitido!")
        break
    else:
        tentativa = tentativa + 1
        print(f{Sua última chance} if tentativa ==2 else ""} Senha incorreta tentativas restantes {3-tentativa}")
else:
    print("Usuário bloqueado....")



numero = 2

while numero <= 10:
    print(numero)
    numero += 2