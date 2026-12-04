#Qualquer opção diferente anulará 
# o voto
#No final deverá ser exibido o total 
# de votos e o percentual de voto de 
# todos candidados.


votos = [0,0,0,0]

print("1 - Candidato X")
print("2 - Candidato Y")
print("3 - Votos em branco")
print("0 = Encerrar votação!")
      
while True:
    voto = int(input("Digite o número do seu voto: "))
    match voto:
        case 0:
            break
        case 1:
            votos[0] += 1
        case 2:
            votos[1] += 1
        case 3:
            votos[2] += 1
        case _:
            print("Voto nulo!")

total_votos = votos[0] + votos[1] + votos[2] + votos[3]
print(f"Total de votos:{total_votos} ")
if total_votos > 0:
    print(f"Candidato X: {votos[0]} votos {(votos[0]/total_de_votos)*100}%")
    print(f"Candidato Y: {votos[1]} votos {(votos[1]/total_de_votos)*100}%")
    print(f"Votos em branco: {votos[2]} votos {(votos[2]/total_de_votos)*100}%")
    print(f"Votos nulos: {votos[3]} votos {(votos[3]/total_de_votos)*1001}%")
else:
    print("Nenhum voto computado.")