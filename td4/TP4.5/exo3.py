phrase = input("Saisir une phrase biomédicale : ")
print("1. En majuscules :", phrase.upper())
print("2. En minuscules :", phrase.lower())
print("3. Nombre de caractères :", len(phrase))
mots = phrase.split()
print("4. Nombre de mots :", len(mots))
voyelles = "aeiouyAEIOUYàâäéèêëîïôöùûüÿ"
nombre_voyelles = 0
for caractere in phrase:
    if caractere in voyelles:
        nombre_voyelles += 1
print("5. Nombre de voyelles :", nombre_voyelles)
print("6. Les mots séparément :")
for mot in mots:
    print(mot)
if len(mots) > 0:
    mot_long = max(mots, key=len)
    print("7. Le mot le plus long :", mot_long)
else:
    print("7. Aucune phrase saisie.")
