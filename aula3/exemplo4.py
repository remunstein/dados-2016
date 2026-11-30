dia_semana = int(input("Digite o nº do dia da semana:"))

match dia_semana:
    case 1:
        print("Domingo")
    case 2:
        print("Segunda")
    case 3:
        print("Terça")
    case 4:
        print("Quarta")
    case 5:
        print("Quinta")
    case 6:
        print("Sexta")
    case 7:
        print("Sábado")
    case _:
        print("Inválido")



nota1 = float(input("Digite a primeira nota:"))
nota2 = float(input("Digite a segunda nota:"))
media = (nota1 + nota2)/2
print(f"Média: {media:.1f}")

match media:
    case media >=9:
        print("Aprovado com louvor")
    case media >=5:
        print("Recuperação")
    case media >=5:
        print("Recuperação")
    case media >=2:
        print("Reprovado")
