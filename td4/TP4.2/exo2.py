
resultat = ("ECG001", "Patient A", 78, "Normal")
identifiant, patient, frequence, etat = resultat
print("2. Identifiant :", identifiant)
print("   Patient :", patient)
print("   Fréquence cardiaque :", frequence, "bpm")
print("   Résultat :", etat)
identifiant, patient = patient, identifiant

print("3. Après échange :")
print("   Identifiant :", identifiant)
print("   Patient :", patient)
nouveau_tuple = (resultat[0], resultat[2], resultat[3])
print("4. Nouveau tuple :", nouveau_tuple)
date = ("26/11/2026",)
tuple_final = nouveau_tuple + date

print("5. Tuple final :", tuple_final)
