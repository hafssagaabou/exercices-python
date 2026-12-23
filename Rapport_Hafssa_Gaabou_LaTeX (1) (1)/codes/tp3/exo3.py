N = int(input("Donner un entier : "))

N = abs(N)
C = 0

if N == 0:
    C = 1
else:
    while N > 0:
        C = C + 1
        N = N // 10

print("Le nombre de chiffres est :", C)
