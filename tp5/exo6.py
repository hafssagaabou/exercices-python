ch=input("donner une chaine:")
RT=""
i=1
while i<len(ch):
   nb=1
   for d in ch[i+1::]:
        if ch[i]!=d:
          break
        nb=nb+i
   RT=RT+ch[i]+ str(nb)
   i=i+nb   
print(RT)