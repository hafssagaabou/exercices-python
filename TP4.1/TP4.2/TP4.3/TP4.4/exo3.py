
# Création du dictionnaire
constantes = {
    "temperature": 37.2,
    "frequence_cardiaque": 78,
    "frequence_respiratoire": 16,
    "saturation_oxygene": 98
}

# 1. Afficher toutes les constantes
print("1. Toutes les constantes :", constantes)

# 2. Afficher la température
print("2. Température :", constantes["temperature"])

# 3. Modifier la fréquence cardiaque à 82
constantes["frequence_cardiaque"] = 82
print("3. Après modification :", constantes)

# 4. Ajouter une nouvelle constante
constantes["pression_arterielle"] = 120
print("4. Après l'ajout :", constantes)

# 5. Afficher toutes les clés et leurs valeurs
print("5. Clés et valeurs :")
for cle, valeur in constantes.items():
    print(cle, ":", valeur)

# 6. Calculer la moyenne des valeurs numériques
moyenne = sum(constantes.values()) / len(constantes)
print("6. Moyenne des constantes :", round(moyenne, 2))

# 7. Créer une liste contenant uniquement les noms des constantes
noms_constantes = list(constantes.keys())
print("7. Noms des constantes :", noms_constantes)
