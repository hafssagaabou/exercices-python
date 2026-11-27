
# Chaîne initiale
identifiant = " p001-2026 "

# 1. Afficher la chaîne initiale
print("1. Chaîne initiale :", repr(identifiant))

# 2. Supprimer les espaces au début et à la fin
identifiant = identifiant.strip()
print("2. Après suppression des espaces :", identifiant)

# 3. Convertir la chaîne en majuscules
identifiant = identifiant.upper()
print("3. En majuscules :", identifiant)

# 4. Remplacer le tiret par un underscore
identifiant = identifiant.replace("-", "_")
print("4. Après remplacement :", identifiant)

# 5. Vérifier si la chaîne commence par P001
if identifiant.startswith("P001"):
    print("5. La chaîne commence par P001.")
else:
    print("5. La chaîne ne commence pas par P001.")

# 6. Vérifier si la chaîne contient 2026
if "2026" in identifiant:
    print("6. La chaîne contient 2026.")
else:
    print("6. La chaîne ne contient pas 2026.")

# 7. Afficher le résultat final
print("7. Résultat final :", identifiant)
