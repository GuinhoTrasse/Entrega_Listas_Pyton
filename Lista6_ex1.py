# Faça um programa que carregue uma lista de seis elementos numéricos inteiros e 
# mostre:
# a. A quantidade de números pares;
# b. Quais são os números pares;
# c. A quantidade de números ímpares;
# d. Quais são os números ímpares.

lista = []
par = []
impar = []

print("Digite 6 números para a lista\n")

for i in range (6):
    numeros = int(input(f"Digite o {i+1} número: "))
    lista.append(numeros)
    if numeros % 2 == 0:
        par.append(numeros)
    else:
        impar.append(numeros)
print(f"Os números pares são: {par}\n a quantidade é de: {len(par)}")
print(f"Os números impares são: {impar}\n a quantidade é de: {len(impar)}")