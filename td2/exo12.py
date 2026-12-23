import math

# Saisie des coefficients
a = float(input("Saisir a : "))
b = float(input("Saisir b : "))
c = float(input("Saisir c : "))

if a == 0:
    if b == 0:
        if c == 0:
            print("Tous les réels sont solutions.")
        else:
            print("Aucune solution.")
    else:
        x = -c / b
        print("La solution est :", x)

else:
    # Calcul du discriminant
    delta = b**2 - 4*a*c

    if delta > 0:
        x1 = (-b - math.sqrt(delta)) / (2*a)
        x2 = (-b + math.sqrt(delta)) / (2*a)

        print("Deux solutions réelles :")
        print("x1 =", x1)
        print("x2 =", x2)

    elif delta == 0:
        x = -b / (2*a)
        print("Une solution réelle double :")
        print("x =", x)

    else:
        print("Aucune solution réelle.")