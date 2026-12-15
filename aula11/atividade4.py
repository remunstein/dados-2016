a = {1,2,3,4,}
b = {3,4,5,6}
print(a | b)
print(a.union(b)) #não retorna os números repetidos

#print(b-a)
#print(b.difference(a))

#print(a&b)
#print(a.intersection(b))

#print(a^b) #retorna os elementos que pertencem somente a um determinado conjunto
#print(a.simetric_difference(b))

#retorna um boleano.
# verifica se todos os elementos de estão em b
#print(a<=b) 
#print(a.issubset(b)) #a é subconjunto de b

#verifica se tudo que está em b está no conjunto a
print(a>=b) 
print(a.issubset(b))

