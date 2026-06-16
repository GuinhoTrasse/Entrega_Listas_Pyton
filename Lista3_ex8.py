# 8. Dados n e uma sequência de n números inteiros positivos, determinar a soma dos
# números pares, dos ímpares e as respectivas quantidades de cada um dos
# subconjuntos.

n = int(input("Quantos números na sequência? "))
somaPar = 0
somaImpar = 0
qtdPar = 0
qtdImpar = 0

for _ in range(n):
    num = int(input("Digite um número inteiro positivo: "))
    if num % 2 == 0:
        somaPar += num
        qtdPar += 1
    else:
        somaImpar += num
        qtdImpar += 1

print(f"Pares: {qtdPar} encontrados, soma = {somaPar}")
print(f"Ímpares: {qtdImpar} encontrados, soma = {somaImpar}")