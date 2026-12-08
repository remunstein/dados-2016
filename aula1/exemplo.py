Exercício 1:

nome = input('Digite o nome: ')

n1 = float(input('Digite a primeira nota: '))
n2 = float(input('Digite a segunda nota: '))
n3 = float(input('Digite a terceira nota: '))
media = (n1 + n2 + n3)/3

if media >= 7:
  situação = 'Aprovado!'
elif media > 5:
  situação = 'Recuperação!'
else: 
  situação = 'Reprovado!'
print(f'{nome} {media:.1f} {situação}')

Exercício 2:

valor = float(input("Valor em reais: "))
if valor <= 0:
    print("Informe um valor positivo.")
else:
    if valor <= 100:
        taxa = 0
    elif valor <= 500:
        taxa = 0.10
    else:
        taxa = 0.15
    final = valor * (taxa)  
    print(f"Original R$ {valor:.2f} | desconto {taxa:.0%} | final R$ {final:.2f}")