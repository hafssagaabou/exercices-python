ch = input("Donner une chaîne : ")

ch2 = ""

for i in range(len(ch)):
    ch2 = ch2 + ch[i].upper()

print("La chaîne en majuscules est :", ch2)
