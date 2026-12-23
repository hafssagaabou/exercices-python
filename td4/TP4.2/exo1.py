
patient = ("P001", "Ahmed", 25, 1.75, 70.5)
print("1. Informations du patient :", patient)
print("2. Identifiant :", patient[0])
print("3. Nom :", patient[1])
print("4. Âge :", patient[2], "ans")
print("5. Taille :", patient[3], "m")
print("   Poids :", patient[4], "kg")
print("6. Nombre d'éléments :", len(patient))
if "Ahmed" in patient:
    print("7. Le nom Ahmed existe dans le tuple.")
else:
    print("7. Le nom Ahmed n'existe pas dans le tuple.")
try:
    patient[2] = 26
except TypeError:
    print("8. Impossible de modifier l'âge : le tuple est immuable.")
