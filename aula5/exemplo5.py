#Montar as estruturas de repetição com repetição de números pares de 01 a 10

for i in range(1, 11):
    if i % 2 == 0:
        print(i)


numero = 2

while numero <= 10:
    print(numero)
    numero += 2


numero = 1
while numero <= 10:
    if numero % 2 == 0:
        print(numero)
    numero = numero + 1