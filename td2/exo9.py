caractere = input("Saisir un caractère : ")

if caractere >= 'A' and caractere <= 'Z':
    print("Lettre majuscule")

elif caractere >= 'a' and caractere <= 'z':
    print("Lettre minuscule")

else:
    print("Autre caractère")