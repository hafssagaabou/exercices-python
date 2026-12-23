texte = input("Entrez la chaîne principale : ")
motif = input("Entrez le motif à chercher : ")

texte_min = texte.lower()
motif_min = motif.lower()

n = len(texte_min)
m = len(motif_min)

trouve = False

if m == 0 or m > n:
    print("Motif vide ou plus long que la chaîne : impossible de chercher.")
else:
    for i in range(n - m + 1):          
        j = 0
        while j < m and texte_min[i + j] == motif_min[j]:
            j += 1                      

        if j == m:                      
            print(f"Motif trouvé à l'indice {i} (position {i + 1})")
            trouve = True
            break                       

    if not trouve:
        print("Motif non trouvé")