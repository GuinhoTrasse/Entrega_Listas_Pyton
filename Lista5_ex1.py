# 1. Crie um programa que exiba um menu interativo para o usuário com opções de conversão de medidas.
# O programa deve rodar continuamente até que o usuário escolha a opção de sair.
# O menu deve ter 3 opções: Converter Celsius para Fahrenheit, Converter Metros para Centímetros e Sair.
# Crie uma função específica para cada cálculo de conversão.
# Se o usuário digitar uma opção que não existe, o programa deve avisar que a opção é inválida e mostrar o menu novamente.

def celsius_para_fahrenheit(c):
    return (c * 9/5) + 32

def metros_para_centimetros(m):
    return m * 100

while True:
    print("\n--- MENU DE CONVERSÃO ---")
    print("1. Celsius para Fahrenheit")
    print("2. Metros para Centímetros")
    print("3. Sair")
    opcao = input("Escolha uma opção: ")

    if opcao == '1':
        c = float(input("Temperatura em Celsius: "))
        print(f"Resultado: {celsius_para_fahrenheit(c)}°F")
    elif opcao == '2':
        m = float(input("Medida em metros: "))
        print(f"Resultado: {metros_para_centimetros(m)}cm")
    elif opcao == '3':
        print("Saindo...")
        break
    else:
        print("Opção inválida! Tente novamente.")