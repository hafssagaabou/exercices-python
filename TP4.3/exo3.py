ensemble_ID = set(ID)
print(ensemble_ID)
len(ensemble_ID)
len(ID)
len(ensemble_ID)
doublons = []

for element in ID:
    if ID.count(element) > 1 and element not in doublons:
        doublons.append(element)
        