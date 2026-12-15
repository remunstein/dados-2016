usuario = {
    'nome':'Mariana',
    'idade':30,
    'endereco':{'rua':'Rua Bingen','bairro':'Bairro Bingen'}
}

#imprimindo conteúdo do dicionário
#print(usuario['nome'],usuario['idade'])

def apresentar(nome,idade,endereco):
    print(nome)
    print(idade)
    print(endereco['rua'],endereco['bairro'])

#apresentar(usuario['nome'], usuario['idade'])
apresentar(**usuario)

numeros =[10,40,50]
def somar(a, b, c):
    print(a+b+c)
somar(*numeros)


usuario1 = {
    'nome':'Mariana',
    'idade':30,
    'endereco':{'rua':'Rua Bingen','bairro':'Bairro Bingen'}
}

usuario2 = {
    'nome':'Renata',
    'idade':47,
    'endereco':{'rua':'Rua Bingen','bairro':'Bairro Bingen'}
}

lista2 = list(zip(usuario1.keys(),usuario1.values()))
print(lista2)