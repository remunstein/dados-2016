def soma(a,b,c):
    #resultado = a+b+c
    #return resultado
    return a+b+c #se não usar return ela retorna o resultado como None pois ela não sabe o valor.

print(f'resultado: {soma(20,40,10)}')

#Parâmetros nomeados
def cadastro(nome,idade):
    print (nome,idade)

cadastro(nome='Roberto', idade=20)

#Parâmetros com valor default
def saudar(nome='Visitante'):
    print(nome)

saudar()
saudar('Renata')