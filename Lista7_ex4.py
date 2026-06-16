# 4 - Crie um programa onde o usuário vai digitando os preços dos produtos que está
# colocando no carrinho de supermercado. Armazene todos os preços em uma lista. O
# cadastro termina quando o usuário digitar um valor negativo.
# Cálculos exigidos: Calcule o valor total da compra. Se o cliente comprou mais de 10
# itens no total, ele ganha um desconto fixo de 5% sobre o valor bruto.
# Saída: Exiba a quantidade total de produtos comprados, o valor bruto, o valor do
# desconto calculado e o valor final a ser pago.

# Inicializamos a lista de produtos vazia
carrinho = []

print("Digite os preços dos produtos")
print("Para encerrar a compra, digite qualquer valor negativo\n")

while True:
    preco = float(input("Digite o preço do produto: "))
    if preco < 0:
        break
    carrinho.append(preco)
quantidade_itens = len(carrinho)

valor_bruto = 0.0
for preco_produto in carrinho:
    valor_bruto += preco_produto
desconto = 0.0
if quantidade_itens > 10:
    desconto = valor_bruto * 0.05

valor_final = valor_bruto - desconto

print(f"Total de itens comprados: {quantidade_itens}")
print(f"Valor Bruto da compra   : R$ {valor_bruto:.2f}")
print(f"Desconto aplicado (5%)  : R$ {desconto:.2f}")
print(f"VALOR FINAL A PAGAR     : R$ {valor_final:.2f}")