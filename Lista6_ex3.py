# 3. Uma escola deseja saber se existem alunos cursando, simultaneamente, as disciplinas
# Lógica e Linguagem de Programação. Coloque os números das matrículas dos alunos
# que cursam Lógica em uma lista, no máximo 10 alunos. Coloque os números das
# matrículas dos alunos que cursam Linguagem de Programação em outra lista, no
# máximo 8 alunos. Mostre o número de matrícula que aparece nas duas listas


matriculas_logica = []
matriculas_lp = []

for i in range (8):
    logica = int(input("Quais os números de matrículas dos alunos que cursam lógica:"))
    matriculas_logica.append(logica)

for a in range (10):
    programacao = int(input("Quais os números de matrículas dos alunos que cursam linguagem de Programação:"))
    matriculas_lp.append(programacao)

print("Alunos matriculados simultaneamente em ambas as disciplinas:")


for matricula in matriculas_logica:    
    if matricula in matriculas_lp:
        print(matricula)
