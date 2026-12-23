chaine = input("Donner une chaîne de caractères : ")
caractere = input("Donner un caractère : ")

compteur = 0

for i in range(len(chaine)):
    if chaine[i] == caractere:
        compteur = compteur + 1

print("Le nombre d'occurrences est :", compteur)
