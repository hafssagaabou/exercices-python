chaine = input("Donner une chaîne de caractères : ")

for i in range(len(chaine) - 1, -1, -1):
    print(chaine[i], end="")
