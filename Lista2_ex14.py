#  Faça um algoritmo que receba três notas, calcule e mostre a média e o conceito
# que segue a tabela abaixo:
# Média Ponderada Conceito
# 8,0 |⎯| 10,0 A
# 7,0 |⎯ 8,0 B
# 6,0 |⎯ 7,0 C
# 5,0 |⎯ 6,0 D
# 0,0 |⎯ 5,0 E

n1= float(input("Digite a sua primeira nota"))
n2= float(input("Digite a sua segunda nota"))
n3= float(input("Digite a sua terceira nota"))

media= (n1 + n2 + n3) / 3

if media <= 10 and media >= 8:
    print(f"{media} Nota A")
elif media < 8 and media >= 7:
    print(f"{media} Nota B")
elif media < 7 and media >=6:
    print(f"{media} Nota C")
elif media < 6 and media >=5:
    print(f"{media} Nota D")
elif media < 5 and media >= 0:
    print(f"{media} Nota E")
else:
    print("Erro, digite as notas certas")