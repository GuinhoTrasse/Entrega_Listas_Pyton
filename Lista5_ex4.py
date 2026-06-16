# Faça uma função que recebe um valor inteiro e verifica se o valor é par ou ímpar. A função deve retornar um valor inteiro. 

def verificar_par(n):
    return 1 if n % 2 == 0 else 0

print(verificar_par(int(input("Digite um número inteiro"))))