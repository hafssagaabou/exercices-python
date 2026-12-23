patient = {"id": "P001", "nom": "Ahmed", "age": 25,
           "taille": 1.75, "poids": 70.5, "groupe_sanguin": "O+"}
print("1. Dictionnaire complet :", patient)
print("2. Nom :", patient["nom"])
print("3. Âge :", patient["age"], "ans")
print("4. Groupe sanguin :", patient["groupe_sanguin"])
patient["poids"] = 72.0
print("5. Nouveau poids :", patient["poids"], "kg")
patient["sexe"] = "M"
print("6. Après l'ajout :", patient)
del patient["taille"]
print("7. Après la suppression :", patient)
print("8. Clés :", list(patient.keys()))
print("9. Valeurs :", list(patient.values()))
print("10. Parcours du dictionnaire :")
for cle, valeur in patient.items():
    print(cle, ":", valeur)
