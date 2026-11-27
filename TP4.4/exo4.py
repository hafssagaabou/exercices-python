
# Création du dictionnaire des patients
patients = {
    "P001": {"nom": "Ahmed", "age": 25, "temperature": 37.1},
    "P002": {"nom": "Sara", "age": 30, "temperature": 36.8},
    "P003": {"nom": "Youssef", "age": 40, "temperature": 37.5}
}

# 1. Afficher les informations de tous les patients
print("1. Informations de tous les patients :")
for identifiant, infos in patients.items():
    print(identifiant, ":", infos)

# 2. Afficher le nom du patient P002
print("2. Nom du patient P002 :", patients["P002"]["nom"])

# 3. Afficher la température du patient P003
print("3. Température de P003 :", patients["P003"]["temperature"])

# 4. Ajouter un quatrième patient
patients["P004"] = {
    "nom": "Fatima",
    "age": 28,
    "temperature": 37.2
}
print("4. Après l'ajout :", patients)

# 5. Modifier l'âge du patient P001
patients["P001"]["age"] = 26
print("5. Nouvel âge de P001 :", patients["P001"]["age"])

# 6. Calculer la température moyenne des patients
somme = 0
for infos in patients.values():
    somme += infos["temperature"]

moyenne = somme / len(patients)
print("6. Température moyenne :", round(moyenne, 2), "°C")

# 7. Afficher les patients dont la température est supérieure à 37.0
print("7. Patients avec une température supérieure à 37.0 :")
for identifiant, infos in patients.items():
    if infos["temperature"] > 37.0:
        print(identifiant, ":", infos["nom"],
              "-", infos["temperature"], "°C")

# 8. Afficher le nombre total de patients
print("8. Nombre total de patients :", len(patients))
