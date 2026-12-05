#Peça o nome de uma pessoa e 4 notas de 0 a 10. 
 # Calcule a média e exiba o nome, a média com uma casa decimal e a situação. 
 # A partir de 7, a pessoa está aprovada. Entre 5 e menos de 7, está em recuperação. 
 # Abaixo de 5, está reprovada. Para este exercício, considere que as notas digitadas são válidas.

nome = input("Digite seu nome: ")

nota1= float(input("Digite a primeira nota: "))
nota2= float(input("Digite a segunda nota: "))
nota3= float(input("Digite a terceira nota: "))
nota4= float(input("Digite a quarta nota: "))

media=(nota1+nota2+nota3+nota4)/4

print(f"Media é {media}")

if media>=7:
    print("Aprovado")
#elif media>=5: 
elif media >=5 and media <7:
    print("Recuperação")
else:
    print("Reprovado")







