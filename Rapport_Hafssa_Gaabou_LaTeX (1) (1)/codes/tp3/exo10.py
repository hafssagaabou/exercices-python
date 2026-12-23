N = int(input("Donner un entier positif : "))

somme = 0
nombre = N

while nombre > 0:
    chiffre = nombre % 10

    fact = 1
    for i in range(1, chiffre + 1):
        fact = fact * i

    somme = somme + fact
    nombre = nombre // 10

if somme == N:
    print("C'est un nombre égal à la somme des factorielles de ses chiffres")
else:
    print("Ce n'est pas un nombre égal à la somme des factorielles de ses chiffres")
