
equip = ["ECG", "IRM", "Scanner", "Échographe", "Moniteur multiparamétrique"]

# 1. Afficher tous les équipements
print("1. Liste des équipements :", equip)

# 2. Ajouter un équipement : Défibrillateur
equip.append("Défibrillateur")
print("2. Après l'ajout :", equip)

# 3. Supprimer Scanner
equip.remove("Scanner")
print("3. Après la suppression :", equip)

# 4. Vérifier si ECG existe dans la liste
if "ECG" in equip:
    print("4. ECG existe dans la liste.")
else:
    print("4. ECG n'existe pas dans la liste.")

# 5. Afficher les équipements dont le nom contient plus de 8 caractères
longs = [e for e in equip if len(e) > 8]
print("5. Équipements de plus de 8 caractères :", longs)

# 6. Afficher le nombre total d'équipements
print("6. Nombre total d'équipements :", len(equip))

# 7. Copier la liste dans une nouvelle variable
equip_copie = equip.copy()

# 8. Afficher les deux listes
print("8. Liste originale :", equip)
print("   Liste copiée :", equip_copie)
