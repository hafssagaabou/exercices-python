ch = input("Donner une chaîne de caractères : ")

inv = ""

for i in range(len(ch) - 1, -1, -1):
    inv = inv + ch[i]

print("La chaîne inversée est :", inv)