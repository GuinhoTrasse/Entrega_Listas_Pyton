# Dado as listas A e B de tamanho 6 e do tipo float faça um programa em C que,
# utilizando um laço de repetição, e, utilizando outro laço, inicialize os valores de ambas
# as listas, some os valores posição por posição e guarde o novo valor na lista A.

lista_A = []
lista_B = []

for i in range(6):
    valor_A = float(input(f"Digite o {i+1}º valor da lista A: "))
    lista_A.append(valor_A)
    
    valor_B = float(input(f"Digite o {i+1}º valor da lista B: "))
    lista_B.append(valor_B)

for i in range(6):
    lista_A[i] = lista_A[i] + lista_B[i]

print(f"Lista: {lista_A}")