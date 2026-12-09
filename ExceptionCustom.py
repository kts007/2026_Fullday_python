class MyException(Exception):
    pass

x = 9

try:
    if x == 9:
        raise MyException("x must be 9  or older.")
    print("Access granted.")
except MyException as e:
    print("Custom Error:", e)

