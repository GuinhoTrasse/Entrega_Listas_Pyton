# Suponha que serão digitados 100 números inteiros via teclado, faça um algoritmo para:
# a. Somar os números positivos
# b. Contar os números negativos.
# c. A média dos números negativos e a média dos números positivos.
# d. A diferença entre o total de números positivos e negativos

pos_soma = 0; pos_qtd = 0
neg_soma = 0; neg_qtd = 0

for _ in range(100):
    n = int(input("Digite um número: "))
    if n >= 0:
        pos_soma += n
        pos_qtd += 1
    else:
        neg_soma += n
        neg_qtd += 1

print(f"Soma positivos: {pos_soma}")
print(f"Qtd negativos: {neg_qtd}")
print(f"Média Positivos: {pos_soma/pos_qtd if pos_qtd > 0 else 0}")
print(f"Média Negativos: {neg_soma/neg_qtd if neg_qtd > 0 else 0}")
print(f"Diferença entre total de (+ e -): {abs(pos_qtd - neg_qtd)}")