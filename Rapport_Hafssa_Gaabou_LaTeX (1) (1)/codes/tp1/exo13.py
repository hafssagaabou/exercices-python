quantite = int(input("Saisir la quantité achetée : "))
prix_unitaire = float(input("Saisir le prix unitaire : "))
prix_total = quantite * prix_unitaire
reduction = prix_total * 15 / 100
prix_final = prix_total - reduction
print("Prix total avant réduction :", prix_total, "DH")
print("Montant de la réduction :", reduction, "DH")
print("Prix final à payer :", prix_final, "DH")
