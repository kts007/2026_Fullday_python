sett = {11,22,44,55,66,77,77,77}
# print(sett)

# sett.add(79)
# print(sett)

# sett.remove(22)
# print(sett)
# sett.remove(22)
# print(22)
# sett.discard(20)
# sett.discard(11)
# print(sett)

# poped = sett.pop()
# print("poped value : ",poped)
# print(sett)

# sett.clear()
# print(sett)

setx = {}
# setx = {11}

# print(setx)
# print(type(setx))

set1 = {1,2,3,11,22,44,55}
set2 = {11,22,33,1,2}

# unionSet = set1 | set2

# print(unionSet)

# interSecionSet =set1 & set2
# print(interSecionSet)

# subset1 = {11,22} >= set1 # false 
# subset1 = {11,22} <= set1 # true

# print(subset1)

# symmetricDiff = set1 ^ set2
# symmetricDiff = set2 ^ set1
# print(symmetricDiff)

# difference = set1 - set2 # exits in set1 but not in set2
difference = set2 - set1 #exits in set2 but not in set1
print(difference)

