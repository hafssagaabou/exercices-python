patients = {
    "P001": {"nom": "Ahmed", "age": 25, "temperature": 37.1},
    "P002": {"nom": "Sara", "age": 30, "temperature": 36.8},
    "P003": {"nom": "Youssef", "age": 40, "temperature": 37.5}
}
print("1. Informations de tous les patients :")
for identifiant, infos in patients.items():
    print(identifiant, ":", infos)
print("2. Nom du patient P002 :", patients["P002"]["nom"])
print("3. Température de P003 :", patients["P003"]["temperature"])
patients["P004"] = {
    "nom": "Fatima",
    "age": 28,
    "temperature": 37.2
}
print("4. Après l'ajout :", patients)
patients["P001"]["age"] = 26
print("5. Nouvel âge de P001 :", patients["P001"]["age"])
somme = 0
for infos in patients.values():
    somme += infos["temperature"]
moyenne = somme / len(patients)
print("6. Température moyenne :", round(moyenne, 2), "°C")
print("7. Patients avec une température supérieure à 37.0 :")
for identifiant, infos in patients.items():
    if infos["temperature"] > 37.0:
        print(identifiant, ":", infos["nom"],
              "-", infos["temperature"], "°C")
print("8. Nombre total de patients :", len(patients))
