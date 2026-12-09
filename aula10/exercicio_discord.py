#Faça um programa para imprimir:
#1
#2 2
#3 3 3
#4 4 4 4
#...
#n n n n n n n n
#Para um n informado pelo usuário. Use uma função que 
#receba um valor n inteiro e imprima até a n-ésima linha.

def imprimir(n):
    for i in range (1,n + 1):
        for j in range(i):
            print(i, end=" ")
        print()

numero = int(input("Digite um número inteiro: "))

imprimir(numero)

#Faça um programa para imprimir:
#1
#1 2
#1 2 3
#1 2 3 4
...
#1 2 3 4 5 ... n-2 n-1 n
#Para um n informado pelo usuário. Use uma função que receba 
#um valor n inteiro e imprima até a n-ésima linha.

def imprimir(n):
    for i in range (1,n + 1):
        for j in range(1, i + 1):
            print(j, end=" ")
        print()

numero = int(input("Digite um número inteiro: "))

imprimir(numero)

#Faça um programa que converta da notação de 24 horas para a notação 
#de 12 horas. Por exemplo, o programa deve converter 14:25 em 2:25 P.M. 
#A entrada é dada em dois inteiros. Deve haver pelo menos duas funções: 
#uma para fazer a conversão e uma para a saída. Registre a informação A.M./P.M. 
#como um valor ‘A’ para A.M. e ‘P’ para P.M. Assim, a função para efetuar 
#as conversões terá um parâmetro formal para registrar se é A.M. ou P.M. 
#Inclua um loop que permita que o usuário repita esse cálculo para novos 
#valores de entrada todas as vezes que desejar.


def converter_hora(hora, minuto, periodo):
    if periodo == "A":
        if hora == 0:
            hora = 12
    else:
        if hora == 12:
            hora = 12
        else: 
             hora = hora - 12

    return hora, minuto

def mostrar_hora(hora, minuto, periodo):
    print(f"{hora}:{minuto:02d} {periodo}")

while True:
    hora = int(input("Digite a hora (0 a 23): "))
    minuto = int(input("Digite os minutos (0 a 59): "))

    if hora < 0 or hora > 23 or minuto < 0 or minuto > 59:
        print("Horário inválido!")
        continue
    if hora < 12:
        periodo = "A.M."
        letra = "A"
    else:
        periodo = "P.M."
        letra = "P"

    hora_convertida, minuto_convertido = converter_hora(hora, minuto, letra)

    mostrar_hora(hora_convertida, minuto_convertido, periodo)

    repetir = input ("Deseja converter outro horário? (S/N): ")

    if repetir.upper() != "S":
        break









