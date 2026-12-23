montant_mad = float(input("Saisir le montant en dirhams (MAD) : "))
taux = float(input("Saisir le taux de conversion MAD vers EUR : "))
montant_eur = montant_mad * taux
print("Le montant en euros est :", montant_eur, "EUR")
