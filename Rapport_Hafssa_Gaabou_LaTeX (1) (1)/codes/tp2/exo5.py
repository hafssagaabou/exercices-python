note = float(input("Donner une note : "))

if note >= 0 and note <= 20:
    print("La note", note, "est valide")
else:
    print("Erreur : la note doit être entre 0 et 20")
