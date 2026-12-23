lettre = input("Donner une lettre : ")
lettre = lettre.lower()

if lettre in "aeiouy":
    print("C'est une voyelle")
else:
    print("C'est une consonne")
