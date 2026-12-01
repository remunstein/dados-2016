idade = 20
possui_habilitação = True

if idade >= 18 and possui_habilitação:
    print("Pode dirigir")
else:
    print("Não pode dirigir")

#TERNÁRIO
print(f"Pode dirigir" if idade >= 18 and not possui_habilitação else "Não pode dirigir")