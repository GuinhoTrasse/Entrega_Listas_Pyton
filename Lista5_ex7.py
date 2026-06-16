# Faça um algoritmo para ler um número até que o usuário opte por terminar a entrada dos dados e, mostre na tela as seguintes
# informações: a média dos números, o maior e o menor número.

numeros = []
while True:
    n = float(input("Digite um número (ou 999 para sair): "))
    if n == 999: break
    numeros.append(n)

if numeros:
    print(f"Média: {sum(numeros)/len(numeros)}")
    print(f"Maior: {max(numeros)} | Menor: {min(numeros)}")