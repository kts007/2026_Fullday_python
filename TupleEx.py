tpl =(1,2,3,4,4,3,3,3,3)
# print(tpl)
# print(tpl[0])
# print(tpl[1])
# print(tpl[2])

# print(type(tpl))


# print("count : ",tpl.count(3))
# print("count : ",tpl.count(4))
# print("count : ",tpl.count(1))
# print("count : ",tpl.count(31))

# print("INdex : ",tpl.index(3))
# print("INdex : ",tpl.index(13))

# print("Len : ",len(tpl))
# print("max : ",max(tpl))
# print("min : ",min(tpl))
# print("sum : ",sum(tpl))

# print("sort : ",sorted(tpl))
# print("tpl : ",tpl)

# print("reverse : ",(tuple(reversed(tpl))))

# print("slice : ",tpl[1:5])

a = (1,2,3)
b = (11,22,33,44)
# concate tuples
# print(a+b)
# print(a * 2)

# print(2 in a)
# print(12 in a)
# print(12 not in a)

# unpacking
x,y,z = a
# print("x : ",x)
# print("y : ",y)
# print("z : ",z)


# for x in tpl:
#     print(x)

# insert into tuple by castig it into List first
# lst = list(tpl)
# print(lst)

# lst.append(300)
# print(lst)
# tpl = tuple(lst)
# print(tpl)

# tpll = ()
# x = (1) # not a tiple
# x = (22,)
# print(x)
# print(type(x))

# x = 1,2,3
# print(x)
# print(type(x))

# x = (11,"Royal",90.0099)
# print(x)

# nested tuple
a = ((11,22),(3,4),(4,5,8,9,"hello"),(33,44,55),(77,88))
# print(a)
#  a[0] -> (11 , 22 )
# a [0] -> index 0 and index 1
# a[0][0]: 112
# a[0][1]: 2
# print(a[0])
# print(a[0][0])

# print(a[-1])
# print(a[-1][0])
# print(a[-1][1])
# print(a[-1][-1])

# print(a[0:4])
# print(a[1:])
# print(a[:2])
# print(a[::-1])
# print(a[2][::-1])


# user = (("cpp ",89),
#         ("Java ",90),
#         ("python ",78)
#         )
# print(user)
# for x in user:
#     print(x)


# for x in user:
#     for marks in x:
#         print(marks)
        
# for sub,marks in user:
#     print(sub , " : ",marks)



print("max ",max(a[3]))