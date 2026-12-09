def calcular_comissao(lista):
    comissao_quant_venda = 20 * len(lista)
    comissao_percentual =  0.01 * sum(lista)    
    return comissao_quant_venda, comissao_percentual

vendas=[200,500,1000,2000,5000,3000] 
comissao1, comissao2 = calcular_comissao(vendas)   
print("Comissão por quantidade:", comissao1)
print("Comissão por percentual:", comissao2)


#print(f'Valor por quantidade: {calcular_comissao(vendas)[0]}')
#print(f'Valor percentual: {calcular_comissao(vendas)[1]}')