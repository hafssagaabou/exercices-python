equipements = {
    "ECG001": "Fonctionnel",
    "IRM001": "En maintenance",
    "SCN001": "Fonctionnel",
    "ECH001": "Hors service"
}
print("1. Tous les équipements :", equipements)
print("2. État de IRM001 :", equipements["IRM001"])
equipements["DEF001"] = "Fonctionnel"
print("3. Après l'ajout :", equipements)
equipements["ECH001"] = "En maintenance"
print("4. Après la modification :", equipements)
del equipements["SCN001"]
print("5. Après la suppression :", equipements)
print("6. Équipements fonctionnels :")
for identifiant, etat in equipements.items():
    if etat == "Fonctionnel":
        print(identifiant, ":", etat)
print("7. Nombre total d'équipements :", len(equipements))
nombre = 0
for etat in equipements.values():
    if etat == "Fonctionnel":
        nombre += 1

print("8. Nombre d'équipements fonctionnels :", nombre)
