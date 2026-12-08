#1)Analise a tupla
#numeros = (12, 7, 25, 8, 42, 15, 30, 3, 18, 21)
#Faça um programa que informe:
#Quantidade de elementos:
#Maior número:
#Menor número:
#Soma:
#Média:
#Quantidade de pares:
#Quantidade de ímpares:
#Quantidade de números maiores que 20:
#Quantidade de números menores que 10:

numeros = (12, 7, 25, 8, 42, 15, 30, 3, 18, 21)

quantidade_elementos = len(numeros)
maior = max(numeros)
menor = min(numeros)
total = sum(numeros)
media = total/quantidade_elementos

pares = 0
impares = 0

for numero in numeros:
    if numero %2 == 0:
        pares = pares + 1
    else:
        impares = impares + 1

quantidade_maior_20 = 0
quantidade_menor_10 = 0

for quantidade in numeros:
    if quantidade > 20:
        quantidade_maior_20 = quantidade_maior_20 + 1
    elif quantidade < 10:
        quantidade_menor_10 = quantidade_menor_10 + 1
print("lista: ",numeros) 
print("quantidade de elementos: ",quantidade_elementos) 
print(maior)
print(menor)
print(total)
print(media)
print(pares)
print(impares)
print(quantidade_menor_10)
print(quantidade_maior_20)


