a = int(input("Saisir le premier entier : "))
b = int(input("Saisir le deuxième entier : "))

if b > a:
    a = b

b = int(input("Saisir le troisième entier : "))

if b > a:
    a = b

b = int(input("Saisir le quatrième entier : "))

if b > a:
    a = b

print("Le plus grand nombre est :", a)