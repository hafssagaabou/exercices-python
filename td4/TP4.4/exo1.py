patient = {
    "id": "P001",
    "nom": "Ahmed",
    "age": 25,
    "taille": 1.75,
    "poids": 70.5,
    "groupe_sanguin": "O+"
}
print("1. Dictionnaire complet :", patient)
print("2. Nom :", patient["nom"])
print("3. Age :", patient["age"])
print("4. Groupe sanguin :", patient["groupe_sanguin"])
patient["poids"] = 72.0
print("5. Nouveau poids :", patient["poids"])
patient["sexe"] = "M"
print("6. Sexe ajouté :", patient["sexe"])
del patient["taille"]
print("7. Après suppression :", patient)
print("8. Toutes les clés :", patient.keys())
print("9. Toutes les valeurs :", patient.values())
print("10. Parcours du dictionnaire :")
for cle, valeur in patient.items():
    print(cle, ":", valeur)
