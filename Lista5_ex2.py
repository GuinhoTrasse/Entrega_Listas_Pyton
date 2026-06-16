# Desenvolva um programa que simule as operações básicas de um caixa eletrônico. O cliente começa com um saldo de R$ 0,00. 
# O programa deve exibir um menu contínuo com as seguintes regras:
# • O menu deve ter 4 opções: Ver Saldo, Depositar, Sacar e Sair.
# • Crie uma função para o depósito e outra para o saque. Ambas devem receber o saldo atual e o valor da operação. Obs: devem retornar o saldo atualizado.
# • A função de saque não pode permitir que o usuário saque um valor maior do que ele tem na conta (deve exibir uma mensagem de erro).
# • Valores de depósito e saque não podem ser negativos

def depositar(saldo, valor):
    if valor > 0:
        return saldo + valor
    print("Erro: Valor de depósito deve ser positivo.")
    return saldo

def sacar(saldo, valor):
    if valor > saldo:
        print("Erro: Saldo insuficiente.")
    elif valor <= 0:
        print("Erro: Valor de saque deve ser positivo.")
    else:
        return saldo - valor
    return saldo

saldo_atual = 0.0
while True:
    print(f"\nSaldo Atual: R$ {saldo_atual:.2f}")
    print("1. Ver Saldo | 2. Depositar | 3. Sacar | 4. Sair")
    opcao = input("Operação: ")

    if opcao == '1':
        print(f"Seu saldo é R$ {saldo_atual:.2f}")
    elif opcao == '2':
        v = float(input("Valor do depósito: "))
        saldo_atual = depositar(saldo_atual, v)
    elif opcao == '3':
        v = float(input("Valor do saque: "))
        saldo_atual = sacar(saldo_atual, v)
    elif opcao == '4':
        break
    else:
        print("Opção inválida.")