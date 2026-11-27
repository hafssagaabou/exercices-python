
# Création du dictionnaire
equipements = {
    "ECG001": "Fonctionnel",
    "IRM001": "En maintenance",
    "SCN001": "Fonctionnel",
    "ECH001": "Hors service"
}

# 1. Afficher tous les équipements
print("1. Tous les équipements :", equipements)

# 2. Afficher l'état de l'équipement IRM001
print("2. État de IRM001 :", equipements["IRM001"])

# 3. Ajouter un nouvel équipement DEF001
equipements["DEF001"] = "Fonctionnel"
print("3. Après l'ajout :", equipements)

# 4. Modifier l'état de ECH001
equipements["ECH001"] = "En maintenance"
print("4. Après la modification :", equipements)

# 5. Supprimer l'équipement SCN001
del equipements["SCN001"]
print("5. Après la suppression :", equipements)

# 6. Afficher uniquement les équipements fonctionnels
print("6. Équipements fonctionnels :")
for identifiant, etat in equipements.items():
    if etat == "Fonctionnel":
        print(identifiant, ":", etat)

# 7. Compter le nombre total d'équipements
print("7. Nombre total d'équipements :", len(equipements))

# 8. Compter le nombre d'équipements fonctionnels
nombre = 0
for etat in equipements.values():
    if etat == "Fonctionnel":
        nombre += 1

print("8. Nombre d'équipements fonctionnels :", nombre)
