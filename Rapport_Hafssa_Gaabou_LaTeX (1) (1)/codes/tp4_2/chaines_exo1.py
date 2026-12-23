identifiant = " p001-2026 "
print("1. Chaîne initiale :", repr(identifiant))
identifiant = identifiant.strip()
print("2. Après suppression des espaces :", identifiant)
identifiant = identifiant.upper()
print("3. En majuscules :", identifiant)
identifiant = identifiant.replace("-", "_")
print("4. Après remplacement :", identifiant)
if identifiant.startswith("P001"):
    print("5. La chaîne commence par P001.")
else:
    print("5. La chaîne ne commence pas par P001.")
if "2026" in identifiant:
    print("6. La chaîne contient 2026.")
else:
    print("6. La chaîne ne contient pas 2026.")
print("7. Résultat final :", identifiant)
