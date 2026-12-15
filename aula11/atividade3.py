#zip - combina duas listas
nomes=['Carlos','Adriano','Maria']
idades=[11,21,45]
dicionario = dict(zip(nomes,idades))
print(dicionario)

tupla = tuple(zip(nomes,idades))
print(tupla)

lista = list(zip(nomes,idades))
print(lista)
