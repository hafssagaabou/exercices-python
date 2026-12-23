rapport = """Patient : Ahmed
Examen : ECG
Frequence cardiaque : 78
Resultat : Normal"""
print("1. Rapport complet :")
print(rapport)
print("2. Nombre de caractères :", len(rapport))
print("3. Nombre d'apparitions de ECG :", rapport.count("ECG"))
if "Normal" in rapport:
    print("4. Le rapport contient le mot Normal.")
else:
    print("4. Le rapport ne contient pas le mot Normal.")
nouveau_rapport = rapport.replace("Normal", "À vérifier")
print("5. Nouveau rapport :")
print(nouveau_rapport)
lignes = rapport.splitlines()
print("6. Rapport séparé en lignes :")
print(lignes)
