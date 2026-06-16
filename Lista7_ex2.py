# 2 - Um pequeno comércio quer analisar as movimentações do dia. Crie um programa
# que receba várias entradas financeiras e armazene-as em uma única lista chamada
# movimentações.
# Valores positivos representam vendas (receitas) e valores negativos representam
# pagamentos (despesas). Pare de registrar quando o usuário digitar 0.
# Cálculos exigidos: Percorra a lista para calcular o total arrecadado (soma dos
# positivos), o total gasto (soma dos negativos) e o saldo final do dia (receitas +
# despesas).
# Saída: Imprima um relatório financeiro simples mostrando esses três valores. Mostre
# também uma mensagem de "Lucro" se o saldo for positivo, ou "Prejuízo" se for
# negativo

movimentacoes = []


print("Digite valores positivos para VENDAS (receitas)")
print("Digite valores negativos para PAGAMENTOS (despesas)")
print("Digite 0 para encerrar o dia e gerar o relatório\n")

while True:
    valor = float(input("Digite o valor da movimentação: "))
    if valor == 0:
        break
    else:
        movimentacoes.append(valor)


total_arrecadado = 0.0 
total_gasto = 0.0  

for i in movimentacoes:
    if i > 0:
        total_arrecadado += i
    else:
        total_gasto += i

saldo_final = total_arrecadado + total_gasto


print(f"Total Arrecadado (Receitas): R$ {total_arrecadado:.2f}")
print(f"Total Gasto (Despesas)     : R$ {total_gasto:.2f}")
print(f"Saldo Final do Dia         : R$ {saldo_final:.2f}")

# Verificação de Lucro ou Prejuízo
if saldo_final > 0:
    print("Lucro")
elif saldo_final < 0:
    print("Prejuízo")