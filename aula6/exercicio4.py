#Peça ao usuário para digitar uma string 
# e verifique se ela é um palíndromo 
# (lê-se igual de trás para frente) usando for.

texto = input("Digite uma palavra: ")
texto_invertido = ""

for letra in texto:
    texto_invertido = letra + texto_invertido
    print(texto_invertido)
if texto == texto_invertido
    print("É um palíndromo!")
else:
    print("Não é um palíndromo!")