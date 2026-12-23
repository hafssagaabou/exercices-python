N = int(input("Entrez N : "))

print("Nombres parfaits entre 1 et", N, ":")
for n in range(1, N + 1):
    somme = 0
    for i in range(1, n):
        if n % i == 0:
            somme += i

    if somme == n:
        print(n)
