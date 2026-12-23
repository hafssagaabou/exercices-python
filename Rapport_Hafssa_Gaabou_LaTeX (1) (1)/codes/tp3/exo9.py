chaine = input("Donner une chaîne de caractères : ")

chaine = chaine.replace(" ", "").lower()

inverse = ""

for i in range(len(chaine) - 1, -1, -1):
    inverse = inverse + chaine[i]

if chaine == inverse:
    print("C'est un palindrome")
else:
    print("Ce n'est pas un palindrome")
