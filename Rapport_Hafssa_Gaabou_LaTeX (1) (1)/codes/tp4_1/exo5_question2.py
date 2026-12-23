N = int(input("Entrez N : "))

print("Nombres d'Armstrong entre 1 et", N, ":")
for n in range(1, N + 1):
    k = len(str(n))
    somme = 0
    temp = n
    while temp > 0:
        chiffre = temp % 10
        somme += chiffre ** k
        temp //= 10

    if somme == n:
        print(n, end=" ")
print()
