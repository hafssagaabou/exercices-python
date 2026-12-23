constantes = {
    "temperature": 37.2,
    "frequence_cardiaque": 78,
    "frequence_respiratoire": 16,
    "saturation_oxygene": 98
}
print("1. Toutes les constantes :", constantes)
print("2. Température :", constantes["temperature"])
constantes["frequence_cardiaque"] = 82
print("3. Après modification :", constantes)
constantes["pression_arterielle"] = 120
print("4. Après l'ajout :", constantes)
print("5. Clés et valeurs :")
for cle, valeur in constantes.items():
    print(cle, ":", valeur)
moyenne = sum(constantes.values()) / len(constantes)
print("6. Moyenne des constantes :", round(moyenne, 2))
noms_constantes = list(constantes.keys())
print("7. Noms des constantes :", noms_constantes)
