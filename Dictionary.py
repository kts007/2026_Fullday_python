student = {
    "name" : "Raghav",
    "age" : 30,
    "marks" : 80,
}

# print(student)
# print(student['name'])
# print(student["marks"])
# print(student["age"])

#new key value added
student['city']  = "Ahmedabad"
# update exiting data
# student["age"] = 36
# del student["age"]
# print(student)

# print("name" in student) #find key exist or not
# print("Raghav" in student) 

# display key
# print(student.keys())
# print(student.values())
# print(student.items())

# for data in student.items():
#     print(data)

# print(student.get("name"))
# print(student.update({"age" : 77}))
# print(student)


# student.pop('age')
# print(student)

# newData = student.copy()
# print(newData)
student.setdefault("marks",0)
print(student)

# remove last inserted value
# print(student.popitem())

newDict = dict.fromkeys(['Eng','Math',"sci"],30)
# print(newDict)

# newDict.clear()
# print(newDict)

# print(len(student))
# print(type(student))

# print(str(student))

print(sorted(student))
print(max(student)) # alpahbatically long string

print(any(student.values()))

print(repr(student))
# representation in string

# print(hash(student))
it = iter(student)

print(next(it))
print(next(it))
print(next(it))

dict1 = ["Math","Eng","Sci"]
dict2 = [70,80,73]

newDict = dict(zip(dict1,dict2))
print(newDict)
