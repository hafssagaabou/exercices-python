A = int(input("Donner A : "))
B = int(input("Donner B : "))

if A <= 0 or B <= 0:
    print("Erreur : A et B doivent être strictement positifs")
elif A % B == 0:
    print(A, "est divisible par", B)
else:
    print(A, "n'est pas divisible par", B)
