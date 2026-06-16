# Escreva um algoritmo para ler um valor e escrever a mensagem “É PAR!” se o
# valor lido for par, ou escrever “É ÍMPAR!” caso contrário.

n1=int(input("Digite um número"))
if n1 % 2 == 0:
    print("É PAR")
else:
    print("É IMPAR")