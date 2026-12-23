
equip = ["ECG", "IRM", "Scanner", "Échographe", "Moniteur multiparamétrique"]
print("1. Liste des équipements :", equip)
equip.append("Défibrillateur")
print("2. Après l'ajout :", equip)
equip.remove("Scanner")
print("3. Après la suppression :", equip)
if "ECG" in equip:
    print("4. ECG existe dans la liste.")
else:
    print("4. ECG n'existe pas dans la liste.")
longs = [e for e in equip if len(e) > 8]
print("5. Équipements de plus de 8 caractères :", longs)
print("6. Nombre total d'équipements :", len(equip))
equip_copie = equip.copy()
print("8. Liste originale :", equip)
print("   Liste copiée :", equip_copie)
