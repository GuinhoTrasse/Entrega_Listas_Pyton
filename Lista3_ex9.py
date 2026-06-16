# 9. Dado um inteiro positivo n, determinar o fatorial de n, que denotamos por n!.

n = int(input("Digite um número para calcular o fatorial: "))
fatorial = 1

if n < 0:
    print("Não existe fatorial de número negativo.")
else:
    for i in range(1, n + 1):
        fatorial *= i
    print(f"{n}! = {fatorial}")