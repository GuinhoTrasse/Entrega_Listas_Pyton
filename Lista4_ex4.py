# 4. Faça um procedimento que recebe por parâmetro os valores necessários para o
# cálculo da fórmula de báskara e imprima as suas raízes, caso seja possível calcular.

def bhaskara(a, b, c):
    if a == 0:
        print("O valor de 'a' não pode ser zero em uma equação do segundo grau.")
        return

    delta = (b ** 2) - (4 * a * c)

    if delta < 0:
        print("A equação não possui raízes reais.")
    elif delta == 0:
        x = -b / (2 * a)
        print(f"A equação possui uma raiz real: {x}")
    else:
        x1 = (-b + (delta ** 0.5)) / (2 * a)
        x2 = (-b - (delta ** 0.5)) / (2 * a)
        print(f"As raízes são: x1 = {x1} e x2 = {x2}")