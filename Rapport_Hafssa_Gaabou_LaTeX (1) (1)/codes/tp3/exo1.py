N = int(input("Saisir un entier naturel N : "))

if N > 0:
    S = 0

    for i in range(1, N + 1):
        S = S + 1/i

    print("La somme S est :", S)

else:
    print("Erreur : N doit être strictement positif.")
