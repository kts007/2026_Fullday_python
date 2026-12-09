
# 1	    + __add__()	Addition
# 2	    - __sub__()	Subtraction
# 3	    * __mul__()	Multiplication
# 4	    / __truediv__()	Division
# 5 	// __floordiv__()	Floor division
# 6	    % __mod__()	Remainder
# 7	    ** __pow__()	Power
# 8	    Comparison methods	Object comparison
# 9	    __add__()	Object addition
# 10	__neg__(), __pos__()	Unary operators
# 11	__len__()	Length
# 12	__str__()	String representation


# Q1. ADDITION OPERATOR (+) USING __add__()

# Question:
# Create a Student class with a marks attribute. Create two
# student objects and overload the + operator to calculate the
# total marks of both students. Normally, Python does not know
# how to add two user-defined objects. Therefore, define the
# __add__() magic method. The method should receive the second
# student object as an argument and return the sum of their marks.
# Finally, create two objects and display their combined marks.
#
# Solution:

class Student:
    def __init__(self, marks):
        self.marks = marks

    def __add__(self, other):
        return self.marks + other.marks

s1 = Student(80)
s2 = Student(90)

print("Q1 Total Marks:", s1 + s2)


# Q2. SUBTRACTION OPERATOR (-) USING __sub__()
#
# Question:
# Create a Calculator class containing one numeric attribute.
# Create two objects with different values. Overload the -
# operator using the __sub__() magic method. When two objects
# are subtracted, the method should subtract the value of the
# second object from the first object. Use self to access the
# first object's value and other to access the second object's
# value. Finally, perform subtraction and display the result.
#
# Solution:

class Calculator:
    def __init__(self, num):
        self.num = num

    def __sub__(self, other):
        return self.num - other.num

a = Calculator(50)
b = Calculator(20)

print("Q2 Subtraction:", a - b)


# Q3. MULTIPLICATION OPERATOR (*) USING __mul__()
#
# Question:
# Create a Product class with a price attribute. Create two
# product objects with different prices. Overload the *
# operator using the __mul__() magic method. The method should
# multiply the price of the first product by the price of the
# second product and return the result. Remember that the *
# operator normally works with numbers, but after defining
# __mul__(), it can also work with your custom objects.
# Display the multiplication result.
#
# Solution:

class Product:
    def __init__(self, price):
        self.price = price

    def __mul__(self, other):
        return self.price * other.price

p1 = Product(10)
p2 = Product(5)

print("Q3 Multiplication:", p1 * p2)


# Q4. DIVISION OPERATOR (/) USING __truediv__()
#
# Question:
# Create a Division class with a num attribute. Create two
# objects containing different numeric values. Overload the /
# operator using the __truediv__() magic method. When the
# division operator is used between two objects, divide the
# first object's value by the second object's value. Use the
# self and other parameters to access both values. Create two
# objects, perform division, and print the result. Ensure that
# the second object's value is not zero.
#
# Solution:

class Division:
    def __init__(self, num):
        self.num = num

    def __truediv__(self, other):
        return self.num / other.num

a = Division(100)
b = Division(10)

print("Q4 Division:", a / b)


# Q5. FLOOR DIVISION (//) USING __floordiv__()
#
# Question:
# Create a FloorDivision class containing a numeric attribute.
# Create two objects and overload the // operator using the
# __floordiv__() magic method. Floor division divides two
# numbers and returns the greatest integer less than or equal
# to the mathematical quotient. For example, 25 // 4 returns
# 6. Define the method so that it performs floor division
# between the values of two objects. Finally, display the
# result by using the // operator between the objects.
#
# Solution:

class FloorDivision:
    def __init__(self, num):
        self.num = num

    def __floordiv__(self, other):
        return self.num // other.num

a = FloorDivision(25)
b = FloorDivision(4)

print("Q5 Floor Division:", a // b)


# Q6. MODULUS OPERATOR (%) USING __mod__()
#
# Question:
# Create a Remainder class with a num attribute. Create two
# objects containing values 25 and 4. Overload the modulus
# operator using the __mod__() magic method. The modulus
# operator returns the remainder after division. For example,
# 25 % 4 returns 1 because 4 goes into 25 six times with
# a remainder of 1. Your method should calculate the remainder
# using the values stored in both objects. Display the result.
#
# Solution:

class Remainder:
    def __init__(self, num):
        self.num = num

    def __mod__(self, other):
        return self.num % other.num

a = Remainder(25)
b = Remainder(4)

print("Q6 Remainder:", a % b)


# Q7. POWER OPERATOR (**) USING __pow__()
#
# Question:
# Create a Power class with a num attribute. Create two objects
# containing a base value and an exponent value. Overload the
# ** operator using the __pow__() magic method. The method
# should calculate the first object's value raised to the
# power of the second object's value. For example, 2 ** 3
# returns 8. Use self and other to access both object values.
# Finally, perform the power operation and display its result.
#
# Solution:

class Power:
    def __init__(self, num):
        self.num = num

    def __pow__(self, other):
        return self.num ** other.num

a = Power(2)
b = Power(3)

print("Q7 Power:", a ** b)


# Q8. EQUAL TO OPERATOR (==) USING __eq__()
#
# Question:
# Create a Student class containing a marks attribute. Create
# two student objects and assign the same marks to both
# students. Overload the == operator using the __eq__() magic
# method. The method should compare the marks of both objects
# and return True if the marks are equal; otherwise, return
# False. This example demonstrates how custom objects can
# be compared using the equality operator. Finally, print
# the result of comparing both student objects.
#
# Solution:

class Student:
    def __init__(self, marks):
        self.marks = marks

    def __eq__(self, other):
        return self.marks == other.marks

s1 = Student(90)
s2 = Student(90)

print("Q8 Equal:", s1 == s2)


# Q9. NOT EQUAL OPERATOR (!=) USING __ne__()
#
# Question:
# Create a Product class with a price attribute. Create two
# product objects with different prices. Overload the !=
# operator using the __ne__() magic method. This method
# should compare the prices of both products and return
# True when the prices are different. It should return
# False when both prices are equal. Use the self and other
# parameters to access the two product prices. Finally,
# compare both objects using != and display the result.
#
# Solution:

class Product:
    def __init__(self, price):
        self.price = price

    def __ne__(self, other):
        return self.price != other.price

p1 = Product(500)
p2 = Product(700)

print("Q9 Not Equal:", p1 != p2)


# Q10. GREATER THAN OPERATOR (>) USING __gt__()
#
# Question:
# Create an Employee class with a salary attribute. Create
# two employee objects with different salary values. Overload
# the greater than operator using the __gt__() magic method.
# The method should compare the salary of the first employee
# with the salary of the second employee. It should return
# True if the first employee earns more and False otherwise.
# Use self.salary and other.salary for comparison. Finally,
# compare the two employees using the > operator.
#
# Solution:

class Employee:
    def __init__(self, salary):
        self.salary = salary

    def __gt__(self, other):
        return self.salary > other.salary

e1 = Employee(50000)
e2 = Employee(40000)

print("Q10 Greater Than:", e1 > e2)


# Q11. LESS THAN OPERATOR (<) USING __lt__()
#
# Question:
# Create a Temperature class with a degree attribute.
# Create two temperature objects with different temperature
# values. Overload the less than operator using the __lt__()
# magic method. The method should compare the temperature
# of the first object with the temperature of the second
# object. Return True when the first temperature is lower
# than the second temperature. Otherwise, return False.
# Finally, compare both objects using the < operator.
#
# Solution:

class Temperature:
    def __init__(self, degree):
        self.degree = degree

    def __lt__(self, other):
        return self.degree < other.degree

t1 = Temperature(25)
t2 = Temperature(35)

print("Q11 Less Than:", t1 < t2)


# Q12. GREATER THAN OR EQUAL (>=) USING __ge__()
#
# Question:
# Create a Person class with an age attribute. Create two
# person objects and assign different ages. Overload the
# >= operator using the __ge__() magic method. The method
# should compare the age of the first person with the age
# of the second person. It should return True when the
# first person's age is greater than or equal to the
# second person's age. Otherwise, return False. Finally,
# compare both objects using the >= operator.
#
# Solution:

class Person:
    def __init__(self, age):
        self.age = age

    def __ge__(self, other):
        return self.age >= other.age

p1 = Person(25)
p2 = Person(20)

print("Q12 Greater Equal:", p1 >= p2)


# Q13. LESS THAN OR EQUAL (<=) USING __le__()
#
# Question:
# Create an Item class with a price attribute. Create two
# item objects with different prices. Overload the <=
# operator using the __le__() magic method. The method
# should compare the price of the first item with the price
# of the second item. It should return True when the first
# item's price is less than or equal to the second item's
# price. Otherwise, it should return False. Finally,
# compare both item objects using the <= operator.
#
# Solution:

class Item:
    def __init__(self, price):
        self.price = price

    def __le__(self, other):
        return self.price <= other.price

i1 = Item(100)
i2 = Item(200)

print("Q13 Less Equal:", i1 <= i2)


# Q14. ADD TWO BANK BALANCES USING __add__()
#
# Question:
# Create a BankAccount class with a balance attribute.
# Create two bank account objects containing different
# account balances. Overload the + operator using the
# __add__() magic method. When two account objects are
# added, the method should return the combined balance.
# For example, if the first account has 10,000 and the
# second account has 15,000, the result should be 25,000.
# Finally, add both objects and display their total balance.
#
# Solution:

class BankAccount:
    def __init__(self, balance):
        self.balance = balance

    def __add__(self, other):
        return self.balance + other.balance

a1 = BankAccount(10000)
a2 = BankAccount(15000)

print("Q14 Total Balance:", a1 + a2)


# Q15. ADD TWO DISTANCES AND RETURN AN OBJECT
#
# Question:
# Create a Distance class with a km attribute. Create two
# distance objects containing different kilometre values.
# Overload the + operator using the __add__() magic method.
# Unlike earlier examples, this method should return a new
# Distance object instead of returning a simple numeric
# value. Create a display() method to print the distance.
# Add both distance objects, store the returned object in
# another variable, and call its display() method to show
# the combined distance.
#
# Solution:

class Distance:
    def __init__(self, km):
        self.km = km

    def __add__(self, other):
        return Distance(self.km + other.km)

    def display(self):
        print("Distance:", self.km, "KM")

d1 = Distance(10)
d2 = Distance(20)

d3 = d1 + d2

print("Q15 Total Distance:")
d3.display()


# Q16. COMBINE TWO SHOPPING CARTS USING __add__()
#
# Question:
# Create a ShoppingCart class with a total attribute.
# Create two shopping cart objects containing different
# purchase totals. Overload the + operator using the
# __add__() magic method. The method should create and
# return a new ShoppingCart object containing the sum of
# both cart totals. Create a display() method to display
# the total amount. Finally, add both shopping cart
# objects, store the returned object, and display its total.
#
# Solution:

class ShoppingCart:
    def __init__(self, total):
        self.total = total

    def __add__(self, other):
        return ShoppingCart(self.total + other.total)

    def display(self):
        print("Cart Total:", self.total)

c1 = ShoppingCart(500)
c2 = ShoppingCart(700)

c3 = c1 + c2

print("Q16 Shopping Cart:")
c3.display()


# Q17. UNARY MINUS OPERATOR (-) USING __neg__()
#
# Question:
# Create a Number class containing a num attribute.
# Create an object with a positive numeric value. Overload
# the unary minus operator using the __neg__() magic method.
# A unary operator works with only one operand. Unlike
# binary subtraction, unary minus does not require two
# objects. When the minus operator is applied to the object,
# the method should return the negative of its stored value.
# Finally, use the unary minus operator and display the result.
#
# Solution:

class Number:
    def __init__(self, num):
        self.num = num

    def __neg__(self):
        return -self.num

n1 = Number(50)

print("Q17 Negative:", -n1)


# Q18. UNARY PLUS OPERATOR (+) USING __pos__()
#
# Question:
# Create a Number class containing a num attribute.
# Create an object with a numeric value. Overload the
# unary plus operator using the __pos__() magic method.
# Unary plus works with only one operand and generally
# preserves the positive value of a number. Define the
# __pos__() method to return the positive value stored
# inside the object. Finally, apply the + operator to
# the object and display the returned value.
#
# Solution:

class Number:
    def __init__(self, num):
        self.num = num

    def __pos__(self):
        return +self.num

n1 = Number(100)

print("Q18 Positive:", +n1)


# Q19. OVERLOAD len() USING __len__()
#
# Question:
# Create a Library class containing a books attribute.
# Store multiple book names inside a list and pass the list
# while creating the Library object. Overload the built-in
# len() function using the __len__() magic method. The
# method should return the number of books available in
# the library. Python automatically calls __len__() when
# the len() function is used with the library object.
# Finally, display the total number of books.
#
# Solution:

class Library:
    def __init__(self, books):
        self.books = books

    def __len__(self):
        return len(self.books)

lib = Library(["Python", "Java", "C++", "HTML"])

print("Q19 Number of Books:", len(lib))


# Q20. OVERLOAD str() USING __str__()
#
# Question:
# Create a Student class containing name and marks attributes.
# Create a student object and assign a name and marks.
# Overload the built-in str() function using the __str__()
# magic method. This method should return a meaningful
# string containing the student's name and marks. Normally,
# printing an object may display its class name and memory
# address. By defining __str__(), we can control how the
# object is represented as readable text. Finally, print
# the student object directly.
#
# Solution:

class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def __str__(self):
        return f"Name: {self.name}, Marks: {self.marks}"

s1 = Student("Arjun", 95)

print("Q20 Student Details:", s1)


# ================================================================
# END OF OPERATOR OVERLOADING
# ================================================================
