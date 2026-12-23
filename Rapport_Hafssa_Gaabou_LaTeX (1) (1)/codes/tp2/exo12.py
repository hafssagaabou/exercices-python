a = float(input("Donner a : "))
b = float(input("Donner b : "))
c = float(input("Donner c : "))

if a == 0:
    if b == 0:
        if c == 0:
            print("Tout réel est solution")
        else:
            print("Aucune solution")
    else:
        print("Équation du premier degré, x =", -c / b)
else:
    delta = b * b - 4 * a * c
    print("Discriminant :", delta)
    if delta > 0:
        x1 = (-b - delta ** 0.5) / (2 * a)
        x2 = (-b + delta ** 0.5) / (2 * a)
        print("Deux solutions : x1 =", x1, "et x2 =", x2)
    elif delta == 0:
        print("Une solution double : x =", -b / (2 * a))
    else:
        print("Pas de solution réelle")
