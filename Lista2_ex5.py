# Faça um algoritmo que leia 5 números e imprima quantos números maiores que 100 foram digitados.

n1=int(input("Digite um número"))
n2=int(input("Digite outro número"))
n3=int(input("Digite outro número"))
n4=int(input("Digite outro número"))
n5=int(input("Digite outro número"))
menor=0

if n1<100:
    menor+=1
if n2<100:
    menor+=1
if n3<100:
    menor+=1
if n4<100:
    menor+=1
if n5<100:
    menor+=1
print(f"Você digitou {menor} números menores que 100")