aluno = {
    'nome':'Antônio',
    'idade': 25,
    'curso':'Programação'
}
aluno['curso'] = 'Programação em Python'
aluno['peso'] = 80
aluno['ativo'] = True

aluno.update({'bairro':'Centro','uf':'RJ'})
#print(aluno['ativo'])

#for valor in aluno.values():
 #   print(valor)

#for nome, curso in aluno.items():
#    print(nome, curso)

print(aluno.get('nome'))

#Criando um dicionário vazio
aluno2 = {}

aluno2['nome'] = input('Digite seu nome: ')
aluno2['idade'] = int(input('Digite sua idade: '))
aluno2['curso'] = input('Digite seu curso: ')
print(aluno)
