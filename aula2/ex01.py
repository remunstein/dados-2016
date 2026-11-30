#Calcule a média de três notas
nota1 = float(input("Digite primeira nota:"))
nota2 = float(input("Digite segunda nota:"))
nota3 = float(input("Digite terceira nota:"))
media = (nota1 + nota2 + nota3) / 3

#print( "A média das notas ", (nota1) , ", " , (nota2), ", ",(nota3), " é igual à: ", (media))
print(f"Com as notas: {nota1:.1f}, {nota2:.1f} e {nota3:.1f} temos uma média de {media:.1f} no total.")
