# IndexError

arr= [11,22,33,44]

try:
    print(arr[5])
except IndexError:
    print("Array index out of bound")