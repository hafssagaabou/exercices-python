
# Création du rapport
rapport = """Patient : Ahmed
Examen : ECG
Frequence cardiaque : 78
Resultat : Normal"""

# 1. Afficher le rapport complet
print("1. Rapport complet :")
print(rapport)

# 2. Compter le nombre de caractères
print("2. Nombre de caractères :", len(rapport))

# 3. Compter le nombre de fois où ECG apparaît
print("3. Nombre d'apparitions de ECG :", rapport.count("ECG"))

# 4. Vérifier si le rapport contient le mot Normal
if "Normal" in rapport:
    print("4. Le rapport contient le mot Normal.")
else:
    print("4. Le rapport ne contient pas le mot Normal.")

# 5. Remplacer Normal par À vérifier dans une nouvelle chaîne
nouveau_rapport = rapport.replace("Normal", "À vérifier")
print("5. Nouveau rapport :")
print(nouveau_rapport)

# 6. Séparer le rapport en lignes avec splitlines()
lignes = rapport.splitlines()
print("6. Rapport séparé en lignes :")
print(lignes)
