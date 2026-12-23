groupe_A = {"Python", "C", "SQL", "Git"}
groupe_B = {"Python", "Java", "SQL", "Linux"}
print("1. Compétences communes :", groupe_A.intersection(groupe_B))
print("2. Compétences propres au groupe A :", groupe_A.difference(groupe_B))
print("3. Compétences propres au groupe B :", groupe_B.difference(groupe_A))
print("4. Toutes les compétences :", groupe_A.union(groupe_B))
if groupe_B.issubset(groupe_A):
    print("5. Le groupe A possède toutes les compétences du groupe B.")
else:
    print("5. Le groupe A ne possède pas toutes les compétences du groupe B.")
