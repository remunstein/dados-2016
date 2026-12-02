frutas = ["morango", "tangerina", "abacaxi", "uva"]

#len = função que retorna o tamanho do vetor
#for tradicional
for i in range(len(frutas)):
    print(i, frutas[i])

#usando o enumerate
for indice, fruta in enumerate(frutas):
    print(indice, fruta)