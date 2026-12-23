
service_A = {"P001", "P002", "P003", "P004", "P005"}
service_B = {"P003", "P004", "P006", "P007"}
print("1. Patients du service A :", service_A)
print("2. Patients du service B :", service_B)
commun = service_A.intersection(service_B)
print("3. Patients communs :", commun)
uniquement_A = service_A.difference(service_B)
print("4. Patients uniquement dans A :", uniquement_A)
uniquement_B = service_B.difference(service_A)
print("5. Patients uniquement dans B :", uniquement_B)
tous = service_A.union(service_B)
print("6. Tous les patients :", tous)
nombre = len(tous)
print("7. Nombre total de patients distincts :", nombre)
