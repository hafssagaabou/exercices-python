
service_A = {"P001", "P002", "P003", "P004", "P005"}
service_B = {"P003", "P004", "P006", "P007"}

# 1. Afficher les patients du service A
print("1. Patients du service A :", service_A)

# 2. Afficher les patients du service B
print("2. Patients du service B :", service_B)

# 3. Identifier les patients suivis par les deux services
commun = service_A.intersection(service_B)
print("3. Patients communs :", commun)

# 4. Patients suivis uniquement par le service A
uniquement_A = service_A.difference(service_B)
print("4. Patients uniquement dans A :", uniquement_A)

# 5. Patients suivis uniquement par le service B
uniquement_B = service_B.difference(service_A)
print("5. Patients uniquement dans B :", uniquement_B)

# 6. Tous les patients suivis par au moins un service
tous = service_A.union(service_B)
print("6. Tous les patients :", tous)

# 7. Nombre total de patients distincts
nombre = len(tous)
print("7. Nombre total de patients distincts :", nombre)
