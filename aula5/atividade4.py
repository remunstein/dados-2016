texto = input("Digite um texto:")
texto_invertido=""

for caracter in texto:
    #print(caracter)
    texto_invertido = caracter + texto_invertido
if texto==texto_invertido:
    print("é um palíndromo!")    
else:
    print("não é palíndromo!")