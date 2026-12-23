
frequences = [72, 75, 80, 78, 85, 90, 76, 82]
print("1. Toutes les fréquences :", frequences)
frequences.append(88)
print("2. Après l'ajout :", frequences)
croissant = sorted(frequences)
print("3. Ordre croissant :", croissant)
decroissant = sorted(frequences, reverse=True)
print("4. Ordre décroissant :", decroissant)
nombre = frequences.count(80)
print("5. Nombre de mesures égales à 80 :", nombre)
if 90 in frequences:
    print("6. La fréquence 90 existe dans la liste.")
else:
    print("6. La fréquence 90 n'existe pas dans la liste.")
superieures = [f for f in frequences if f > 80]
print("7. Fréquences supérieures à 80 :", superieures)
moyenne = sum(frequences) / len(frequences)
print("8. Moyenne des fréquences :", round(moyenne, 2), "bpm")
