
resultat = ("ECG001", "Patient A", 78, "Normal")

# 1. Décomposer le tuple dans quatre variables
identifiant, patient, frequence, etat = resultat

# 2. Afficher chaque variable séparément
print("2. Identifiant :", identifiant)
print("   Patient :", patient)
print("   Fréquence cardiaque :", frequence, "bpm")
print("   Résultat :", etat)

# 3. Échanger les valeurs de deux variables
identifiant, patient = patient, identifiant

print("3. Après échange :")
print("   Identifiant :", identifiant)
print("   Patient :", patient)

# 4. Créer un nouveau tuple contenant l'identifiant,
# la fréquence et le résultat
nouveau_tuple = (resultat[0], resultat[2], resultat[3])
print("4. Nouveau tuple :", nouveau_tuple)

# 5. Concaténer avec un tuple contenant la date de mesure
date = ("26/11/2026",)
tuple_final = nouveau_tuple + date

print("5. Tuple final :", tuple_final)
