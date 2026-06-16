# 4. Dado uma lista A de tamanho 8 e do tipo inteiro faça um programa em Python que,
# utilizando um laço de repetição, receba os valores de entrada e, utilizando outro laço
# de repetição, verifique qual o maior valor da lista e apresente esse valor.

lista_1 = []

print("Digite 8 números inteiros:")
for i in range(8):
    numero = int(input(f"Digite o número {i + 1}: "))
    lista_1.append(numero)

maior_valor = lista_1[0]

# O laço 'for' vai usar a variável 'num' para olhar cada elemento da lista
for i in lista_1:
    # Se o número atual que estamos olhando for maior do que o que temos guardado...
    if i > maior_valor:
        # Atualizamos a variável com esse novo valor mais alto
        maior_valor = i

print(f"O maior valor encontrado na lista foi: {maior_valor}")