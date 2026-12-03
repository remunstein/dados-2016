frutas = ["morango", "tangerina", "abacaxi", "uva"]

frutas = frutas + ["carambola"]
frutas.append("laranja") #insere o elemento no final da lista
frutas.insert(1,"kiwi") #insere o elemento no inicio da lista em uma determinada posição
frutas.append(input("Digite uma fruta: "))
frutas.remove("laranja") 
frutas.pop() #remove o ultimo elemento da lista
del frutas[0]
print(frutas)
