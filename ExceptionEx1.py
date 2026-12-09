
# a = 90
# b = 0
# try:
#     division = a/b
#     print(division)
# except ZeroDivisionError:
#     print("Denominator should not be Zero")

# except Exception:
#     print("Something went Wrong...")

# else:
#     print("All is Well")
    
# finally:
#     print("I m always here")



# class MyException(Exception):
#     pass
# class ATM:
#     def __init__(self):
#         self.balance = 25000
#     def withdrawal(self,amount):
#         self.amount = amount
#         print(type(amount))
#         # if type(amount) != int:   
#         #     raise TypeError("Amount must be numeric")
#         # if not isinstance(amount,int) :
#         #     print("-----------------")
#         #     raise TypeError("Amount must be numeric")
#         if amount <= 0:
#             raise ValueError("Amount must be greater than zero")
#         if amount > self.balance:
#             raise MyException("Insufficient balance")
#         self.balance -= amount
#         print("Withdrawal successful")
#         print("Remaining balance:", self.balance)

# a = ATM()
# try:
#     amt = input("Enter the amount :")
#     a.withdrawal(amt)
# except TypeError as e:
#     print(e)
# except ValueError as e:
#     print(e)
# except MyException as e:
#     print(e)

class InsufficientBalance(Exception):
    pass


class ATM:

    def __init__(self, balance):
        self.balance = balance

    def withdraw(self, amount):

        try:
            if not isinstance(amount, (int, float)):
                raise TypeError("Amount must be numeric")

            if amount <= 0:
                raise ValueError("Amount must be positive")

            if amount > self.balance:
                raise InsufficientBalance("Insufficient balance")

            self.balance -= amount
            print("Withdrawal successful")
            print("Balance:", self.balance)

        except TypeError as e:
            print(e)

        except ValueError as e:
            print(e)

        except InsufficientBalance as e:
            print(e)


obj = ATM(25000)
obj.withdraw(5000)
obj.withdraw(30000)
obj.withdraw(-500)
obj.withdraw("hello")
