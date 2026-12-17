n = int(input("Entrez un entier positif : "))

k = len(str(n))

somme = 0
temp = n
while temp > 0:
    chiffre = temp % 10        
    somme += chiffre ** k
    temp //= 10               

if n > 0 and somme == n:
    print(n, "est un nombre d'Armstrong")
else:
    print(n, "n'est pas un nombre d'Armstrong")