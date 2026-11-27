
# Demander à l'utilisateur de saisir une phrase
phrase = input("Saisir une phrase biomédicale : ")

# 1. Afficher la phrase en majuscules
print("1. En majuscules :", phrase.upper())

# 2. Afficher la phrase en minuscules
print("2. En minuscules :", phrase.lower())

# 3. Compter le nombre de caractères
print("3. Nombre de caractères :", len(phrase))

# 4. Compter le nombre de mots
mots = phrase.split()
print("4. Nombre de mots :", len(mots))

# 5. Compter le nombre de voyelles
voyelles = "aeiouyAEIOUYàâäéèêëîïôöùûüÿ"
nombre_voyelles = 0

for caractere in phrase:
    if caractere in voyelles:
        nombre_voyelles += 1

print("5. Nombre de voyelles :", nombre_voyelles)

# 6. Afficher les mots séparément
print("6. Les mots séparément :")
for mot in mots:
    print(mot)

# 7. Afficher le mot le plus long
if len(mots) > 0:
    mot_long = max(mots, key=len)
    print("7. Le mot le plus long :", mot_long)
else:
    print("7. Aucune phrase saisie.")
