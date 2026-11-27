
frequences = [72, 75, 80, 78, 85, 90, 76, 82]

# 1. Afficher toutes les fréquences
print("1. Toutes les fréquences :", frequences)

# 2. Ajouter une nouvelle mesure
frequences.append(88)
print("2. Après l'ajout :", frequences)

# 3. Trier par ordre croissant
croissant = sorted(frequences)
print("3. Ordre croissant :", croissant)

# 4. Trier par ordre décroissant
decroissant = sorted(frequences, reverse=True)
print("4. Ordre décroissant :", decroissant)

# 5. Compter le nombre de mesures égales à 80
nombre = frequences.count(80)
print("5. Nombre de mesures égales à 80 :", nombre)

# 6. Rechercher si la fréquence 90 existe
if 90 in frequences:
    print("6. La fréquence 90 existe dans la liste.")
else:
    print("6. La fréquence 90 n'existe pas dans la liste.")

# 7. Créer une liste des fréquences supérieures à 80
superieures = [f for f in frequences if f > 80]
print("7. Fréquences supérieures à 80 :", superieures)

# 8. Calculer la moyenne des fréquences
moyenne = sum(frequences) / len(frequences)
print("8. Moyenne des fréquences :", round(moyenne, 2), "bpm")
