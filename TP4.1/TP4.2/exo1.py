
patient = ("P001", "Ahmed", 25, 1.75, 70.5)

# 1. Afficher le tuple complet
print("1. Informations du patient :", patient)

# 2. Afficher l'identifiant du patient
print("2. Identifiant :", patient[0])

# 3. Afficher le nom du patient
print("3. Nom :", patient[1])

# 4. Afficher l'âge du patient
print("4. Âge :", patient[2], "ans")

# 5. Afficher la taille et le poids
print("5. Taille :", patient[3], "m")
print("   Poids :", patient[4], "kg")

# 6. Afficher le nombre d'éléments du tuple
print("6. Nombre d'éléments :", len(patient))

# 7. Vérifier si le nom Ahmed existe dans le tuple
if "Ahmed" in patient:
    print("7. Le nom Ahmed existe dans le tuple.")
else:
    print("7. Le nom Ahmed n'existe pas dans le tuple.")

# 8. Essayer de modifier l'âge du patient
try:
    patient[2] = 26
except TypeError:
    print("8. Impossible de modifier l'âge : le tuple est immuable.")
