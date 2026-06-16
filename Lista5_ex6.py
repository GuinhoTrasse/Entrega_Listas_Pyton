# Faça uma função que recebe por parâmetro o tempo de duração de uma fábrica expressa em segundos e imprima esse tempo em horas, minutos e segundos. 

def converter_tempo(segundosTotais):
    horas = segundosTotais // 3600
    minutos = (segundosTotais % 3600) // 60
    segundos = segundosTotais % 60
    print(f"{horas}h {minutos}m {segundos}s")

converter_tempo(int(input("Digite o tempo em segundos")))