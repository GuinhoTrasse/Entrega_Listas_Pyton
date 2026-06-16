# Fazer um algoritmo, que considerando três valores informados pelo usuário, mostrar se eles correspondem ou não aos comprimentos dos lados de um
# triângulo. Em caso positivo, mostrar se é um triângulo eqüilátero, isósceles ou escaleno.
# Obs:
# - O comprimento de cada lado de um triângulo é menor do que a soma dos comprimentos dos outros dois lados.
# - Triângulo Eqüilátero: tem os comprimentos dos três lados iguais.
# - Triângulo Isósceles – tem os comprimentos de dois lados iguais.
# - Triângulo Escaleno – tem os comprimentos de seus três lados diferentes.

l1=float(input("Digite o primeiro valor"))
l2=float(input("Digite o segundo valor"))
l3=float(input("Digite o terceiro valor"))

if l1 > l2 + l3 or l2 > l1 + l3 or l3 > l1 + l2:
    print("Não corresponde aos comprimentos dos lados do triângulo")
else:
    if l1 == l2 and l2 == l3:
        print("O triângulo é Equilátero")
    elif l1 == l2 or l1 == l3 or l2 == l3:
        print("O triângulo é Isósceles")
    else:
        print("O triângulo é Escaleno")