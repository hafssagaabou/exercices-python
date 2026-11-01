ch = input("Donner une chaîne : ")
car = input("Donner un caractère : ")

C = 0

for i in range(len(ch)):
    if ch[i] == car:
        C = C + 1

print("Le nombre d'occurrences est :", C)