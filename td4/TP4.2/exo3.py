
appareil_1 = (72, 75, 78, 80)
appareil_2 = (74, 76, 79, 82)
print("1. Comparaison des deux tuples :")
print("Appareil 1 :", appareil_1)
print("Appareil 2 :", appareil_2)
print("Les deux tuples sont-ils égaux ?", appareil_1 == appareil_2)
mesures = appareil_1 + appareil_2
print("2. Toutes les mesures :", mesures)
print("3. Mesures de l'appareil 1 :", appareil_1)
print("   Mesures de l'appareil 2 :", appareil_2)
moyenne_1 = sum(appareil_1) / len(appareil_1)
moyenne_2 = sum(appareil_2) / len(appareil_2)
print("4. Moyenne de l'appareil 1 :", moyenne_1, "bpm")
print("   Moyenne de l'appareil 2 :", moyenne_2, "bpm")
if moyenne_1 > moyenne_2:
    print("5. L'appareil 1 possède la moyenne la plus élevée.")
elif moyenne_2 > moyenne_1:
    print("5. L'appareil 2 possède la moyenne la plus élevée.")
else:
    print("5. Les deux appareils ont la même moyenne.")
