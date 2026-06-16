# Fazer um algoritmo para ajudar a bilheteria do metrô. O operador deve informar
# o tipo do bilhete (unitário, duplo ou 10 viagens) e o valor pago pelo passageiro.
# O sistema deve mostrar, então, a quantidade de bilhetes possíveis e o troco que o
# passageiro deve receber.
# Considere a seguinte tabela de preço:
# Bilhete unitário ..................................... 1,30
# Bilhete duplo ........................................ 2,60
# Bilhete de 10 viagens ......................... 12,00

precos = {1: 1.30, 2: 2.60, 3: 12.00}

bilhete = int(input("Digite o número do bilhete:\n1) Unitário (R$1.30)\n2) Duplo (R$2.60)\n3) 10 viagens (R$12.00)\n"))

if bilhete not in precos:
    print("Erro: Digite 1, 2 ou 3!")
else:
    valorbilhete = precos[bilhete]
    dinheiro = float(input(f"Valor do bilhete: R${valorbilhete:.2f}. Digite o valor pago: "))
    quantidade = int(dinheiro // valorbilhete) 
    troco = dinheiro % valorbilhete 
    if dinheiro < valorbilhete:
        print("Dinheiro insuficiente!")
    else:
        nomes = {1: "unitário", 2: "duplo", 3: "10 viagens"}
        print(f"Você comprou {quantidade} bilhete(s) {nomes[bilhete]}.")
        print(f"Troco: R${troco:.2f}")