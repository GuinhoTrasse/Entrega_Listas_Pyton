# Faça uma função que receba 3 valores inteiros por parâmetro e imprima-os ordenados em ordem crescente. 

def ordenar_tres(a, b, c):
    lista = [a, b, c]
    lista.sort()
    print(f"Ordenados: {lista[0]}, {lista[1]}, {lista[2]}")

num1 = int(input("Digite o primeiro número: "))
num2 = int(input("Digite o segundo número: "))
num3 = int(input("Digite o terceiro número: "))

ordenar_tres(num1, num2, num3)