chaine = input("Donner une chaîne de caractères : ")

resultat = ""

for caractere in chaine:
    if caractere not in resultat:
        resultat = resultat + caractere

print("Les caractères distincts sont :", resultat)