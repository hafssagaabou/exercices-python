
# Création du dictionnaire
patient = {
    "id": "P001",
    "nom": "Ahmed",
    "age": 25,
    "taille": 1.75,
    "poids": 70.5,
    "groupe_sanguin": "O+"
}

# 1. Afficher le dictionnaire complet
print("1. Dictionnaire complet :", patient)

# 2. Afficher le nom du patient
print("2. Nom :", patient["nom"])

# 3. Afficher l'âge du patient
print("3. Age :", patient["age"])

# 4. Afficher le groupe sanguin
print("4. Groupe sanguin :", patient["groupe_sanguin"])

# 5. Modifier le poids à 72.0
patient["poids"] = 72.0
print("5. Nouveau poids :", patient["poids"])

# 6. Ajouter la clé sexe
patient["sexe"] = "M"
print("6. Sexe ajouté :", patient["sexe"])

# 7. Supprimer la clé taille
del patient["taille"]
print("7. Après suppression :", patient)

# 8. Afficher toutes les clés
print("8. Toutes les clés :", patient.keys())

# 9. Afficher toutes les valeurs
print("9. Toutes les valeurs :", patient.values())

# 10. Parcourir le dictionnaire avec une boucle for
print("10. Parcours du dictionnaire :")
for cle, valeur in patient.items():
    print(cle, ":", valeur)
