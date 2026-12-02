#somente sai do laço de repição a partir do momento que coloca break

while True:
    numero = int(input("Digite um nº:"))
    if numero == 0:
        print("zero!")
        break
    print("Nº diferente de zero! Saída do programa digite 0")
print("Fim de programa!")