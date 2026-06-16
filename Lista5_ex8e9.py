# 8. Faça um algoritmo que leia o nome, salário e número de filhos de 100 pessoas, e calcule:
# a. O salário médio das pessoas que possuam 2 filhos
# b. O salário médio das que não possuem filhos
# c. Qual a média salarial maior, entre os que têm um e dois filhos
# d. O salário médio geral

# 9. Agora repita o exercício anterior para um número indefinido de pessoas

def processarDados():
    somas = {"geral": 0, "0_filhos": 0, "1_filho": 0, "2_filhos": 0}
    contagem = {"geral": 0, "0_filhos": 0, "1_filho": 0, "2_filhos": 0}

    while True:
        nome = input("Nome (ou 'fim' para parar): ")
        if nome.lower() == 'fim': break
        
        salario = float(input("Salário: "))
        filhos = int(input("Número de filhos: "))

        somas["geral"] += salario
        contagem["geral"] += 1

        if filhos == 0:
            somas["0_filhos"] += salario
            contagem["0_filhos"] += 1
        elif filhos == 1:
            somas["1_filho"] += salario
            contagem["1_filho"] += 1
        elif filhos == 2:
            somas["2_filhos"] += salario
            contagem["2_filhos"] += 1


    m_geral = somas["geral"] / contagem["geral"] if contagem["geral"] > 0 else 0
    m0 = somas["0_filhos"] / contagem["0_filhos"] if contagem["0_filhos"] > 0 else 0
    m1 = somas["1_filho"] / contagem["1_filho"] if contagem["1_filho"] > 0 else 0
    m2 = somas["2_filhos"] / contagem["2_filhos"] if contagem["2_filhos"] > 0 else 0

    print(f"Média Geral: {m_geral}")
    print(f"Média (0 filhos): {m0}")
    print(f"Média (2 filhos): {m2}")
    print("Maior média entre 1 e 2 filhos:", "1 filho" if m1 > m2 else "2 filhos")