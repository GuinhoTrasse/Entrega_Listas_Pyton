# 1 - Crie duas listas vazias: nomes e medias. Escreva um programa que peça ao usuário
# para digitar o nome de 5 alunos e a média final de cada um. Guarde os nomes na 
# primeira lista e as médias na segunda lista. 
# Cálculos exigidos: Após o cadastro, o programa deve percorrer as listas e calcular a 
# média geral da turma. 
# Saída: Imprima o nome de cada aluno ao lado de sua nota e, ao final, informe quantos 
# alunos ficaram acima da média geral da turma.

nomes = []
media = []
somaNotas = 0.0
mediaAcima = 0

for i in range (5):
    alunos = input(f"Digite o nome do {i+1} aluno")
    nomes.append(alunos)

for i in range (5): 
    notas = float(input(f"Digite a media final do {i+1} aluno"))
    media.append(notas)
    somaNotas += notas

    media_geral = somaNotas / 5

for i in range(5):
    print(f"Aluno: {nomes[i]} | Nota: {media[i]}")
    
    if media[i] > media_geral:
        mediaAcima += 1

print(f"Média geral da turma: {media_geral:.2f}")
print(f"{mediaAcima} alunos ficaram com a nota acima da média geral da turma.")