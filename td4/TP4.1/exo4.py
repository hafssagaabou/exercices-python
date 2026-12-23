
patient_A = [36.8, 37.2, 37.0, 36.9]
patient_B = [37.1, 38.0, 37.5, 37.3]
mesures = patient_A + patient_B
print("1. Liste fusionnée :", mesures)
moyenne = sum(mesures) / len(mesures)
print("2. Moyenne des mesures :", round(moyenne, 2), "°C")
print("3. Valeur maximale :", max(mesures), "°C")
print("4. Valeur minimale :", min(mesures), "°C")
superieures = [m for m in mesures if m > 37.5]
print("5. Mesures supérieures à 37.5 :", superieures)
mesures_triees = sorted(mesures)
print("6. Mesures triées :", mesures_triees)
