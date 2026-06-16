# Faça um programa que carregue uma lista com oito números inteiros e mostre:
# a. Os números múltiplos de dois;
# b. Os números múltiplos de três;

m_dois = []
m_três = []
print ("Digite 8 números para a lista\n")


for i in range(8):
    numeros = int(input(f"Digite o {i+1} número: "))
    if numeros % 2 == 0:
        m_dois.append(numeros)
    if numeros % 3 == 0:
        m_três.append(numeros)

print(f"Os números que você digitou que são multiplos de 3 são: {m_três}\nOs números que você digitou que são multiplos de 2 são: {m_dois}")