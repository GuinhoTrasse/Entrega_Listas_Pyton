# 5 - Uma empresa fez uma pesquisa de satisfação onde as notas possíveis eram apenas 1
# (Ruim), 2 (Bom) e 3 (Excelente). Crie uma lista longa simulando as respostas de 20
# clientes (ex: votos = [1, 2, 3, 2, 2, 1, 3, ...]).
# Cálculos exigidos: Crie uma lógica para contar quantas vezes cada nota aparece na
# lista. Em seguida, calcule o percentual que cada categoria representa em relação ao total
# de 20 votos.
# Saída: Imprima um relatório gerencial informando a quantidade absoluta de votos e a
# porcentagem para "Ruim", "Bom" e "Excelente". Indique também qual foi a avaliação
# vencedora (a que teve mais votos).

votos = [3, 2, 1, 3, 2, 2, 3, 1, 2, 3, 3, 2, 1, 3, 2, 2, 3, 1, 3, 2]

total_ruim = 0      
total_bom = 0
total_excelente = 0

for voto in votos:
    if voto == 1:
        total_ruim += 1
    elif voto == 2:
        total_bom += 1
    elif voto == 3:
        total_excelente += 1

total_votos = len(votos)

pct_ruim = (total_ruim / total_votos) * 100
pct_bom = (total_bom / total_votos) * 100
pct_excelente = (total_excelente / total_votos) * 100

if total_ruim > total_bom and total_ruim > total_excelente:
    vencedor = "Ruim"
elif total_bom > total_ruim and total_bom > total_excelente:
    vencedor = "Bom"
else:
    vencedor = "Excelente"

print(f"Total de Clientes Entrevistados: {total_votos}")
print(f"Nota 1 (Ruim): {total_ruim} votos ({pct_ruim:.1f}%)")
print(f"Nota 2 (Bom): {total_bom} votos ({pct_bom:.1f}%)")
print(f"Nota 3 (Excelente): {total_excelente} votos ({pct_excelente:.1f}%)")
print(f"Avaliação Vencedora: {vencedor}")