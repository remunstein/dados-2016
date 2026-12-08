funcionarios = (
    ("Ana",5000),
    ("Cristina",9000),
    ("Arthur", 3500)
)


#for f in funcionarios:
 #   print(f)
 #   print(f[1])

#Mostrar o total geral pago aos funcionarios
salario_total = 0
for f in funcionarios:
    salario_total = salario_total + (f[1]) #soma o salário de cada funcionário ao total
    print(salario_total)