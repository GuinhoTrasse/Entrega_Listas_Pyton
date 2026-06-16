# 10. Encontre todos os números primos entre 2 e 20.000.

for i in range(2, 20001):
    primo = True
    for divisor in range(2, i):
        if i % divisor == 0:
            primo = False
    if primo == True:
        print(i, end=" ")