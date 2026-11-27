
temperatures = [36.8, 37.1, 37.5, 38.2, 37.9, 37.4]

# 1. Afficher la liste des températures
print("1. Liste des températures :", temperatures)

# 2. Afficher la première et la dernière température
print("2. Première température :", temperatures[0])
print("   Dernière température :", temperatures[-1])

# 3. Afficher la température enregistrée à la troisième heure
print("3. Température à la troisième heure :", temperatures[2])

# 4. Ajouter une nouvelle température : 37.2
temperatures.append(37.2)
print("4. Après l'ajout :", temperatures)

# 5. Modifier la deuxième température par 37.0
temperatures[1] = 37.0
print("5. Après la modification :", temperatures)

# 6. Supprimer la température 38.2
temperatures.remove(38.2)
print("6. Après la suppression :", temperatures)

# 7. Afficher le nombre de températures enregistrées
print("7. Nombre de températures :", len(temperatures))

# 8. Calculer la température moyenne
moyenne = sum(temperatures) / len(temperatures)
print("8. Température moyenne :", round(moyenne, 2), "°C")

# 9. Afficher la température maximale et minimale
print("9. Température maximale :", max(temperatures), "°C")
print("   Température minimale :", min(temperatures), "°C")

# 10. Afficher les températures supérieures à 37.5 °C
superieures = [t for t in temperatures if t > 37.5]
print("10. Températures supérieures à 37.5 °C :", superieures)
