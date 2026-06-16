# Faça uma função que recebe um valor inteiro e verifica se o valor é positivo ou negativo. A função deve retornar um valor inteiro. 

def verificar_positivo(n):
    return 1 if n >= 0 else 0

print(verificar_positivo(int(input("Digite um número inteiro"))))