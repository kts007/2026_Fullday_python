# macth case
print("\n1. Gujju \n2 pubjabi \n3 Chini")
x = int(input("Enter a value : "))

match (x):
    case 1:
        print("GUjju")
    case _ :
        print("invalid choice")