
patient_A = [36.8, 37.2, 37.0, 36.9]
patient_B = [37.1, 38.0, 37.5, 37.3]

# 1. Fusionner les deux listes
mesures = patient_A + patient_B
print("1. Liste fusionnée :", mesures)

# 2. Calculer la moyenne des mesures
moyenne = sum(mesures) / len(mesures)
print("2. Moyenne des mesures :", round(moyenne, 2), "°C")

# 3. Trouver la valeur maximale
print("3. Valeur maximale :", max(mesures), "°C")

# 4. Trouver la valeur minimale
print("4. Valeur minimale :", min(mesures), "°C")

# 5. Afficher les mesures supérieures à 37.5
superieures = [m for m in mesures if m > 37.5]
print("5. Mesures supérieures à 37.5 :", superieures)

# 6. Créer une liste triée par ordre croissant
mesures_triees = sorted(mesures)
print("6. Mesures triées :", mesures_triees)
