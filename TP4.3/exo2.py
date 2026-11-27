
ID = ["EQ001", "EQ002", "EQ003", "EQ002",
      "EQ004", "EQ001", "EQ005", "EQ003"]

# 1. Convertir la liste en ensemble
ensemble_ID = set(ID)
print("1. Ensemble des identifiants :", ensemble_ID)

# 2. Afficher les identifiants uniques
print("2. Identifiants uniques :", ensemble_ID)

# 3. Déterminer le nombre d'identifiants uniques
print("3. Nombre d'identifiants uniques :", len(ensemble_ID))

# 4. Comparer le nombre d'éléments de la liste et de l'ensemble
print("4. Nombre d'éléments dans la liste :", len(ID))
print("   Nombre d'éléments dans l'ensemble :", len(ensemble_ID))

# 5. Identifier les identifiants apparaissant plusieurs fois
doublons = []

for element in ID:
    if ID.count(element) > 1 and element not in doublons:
        doublons.append(element)

print("5. Identifiants apparaissant plusieurs fois :", doublons)
