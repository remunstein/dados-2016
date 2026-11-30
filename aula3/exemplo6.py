hora = int(input("Digite a hora (0 a 23): "))
if hora >= 8 and hora <= 12:
    print("Horário comercial")
elif hora >= 13 and hora <= 14:
    print("Horário de almoço")
else: 
    print("Loja fechada")


idade = int(input("Digite a idade (01 a 17): "))
if idade <= 12:
    print("Menor de idade")
elif idade >= 12 and idade <= 17:
    print("Adolescente")
elif idade >= 18: 
    print("Você é adulto")