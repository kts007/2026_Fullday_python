# KeyError

user = {
    "name" : "Raghav",
    "age" : 60
}
try:
    print(user['course'])
except KeyError:
    print("Use declared key only")