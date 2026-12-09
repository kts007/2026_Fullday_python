#  Polymorphism in Python

#  1. What is Polymorphism?

# Poly = Many

# Morph = Forms

# Polymorphism means one name, many forms.

# In Python, the same method or operator can perform different tasks depending on the object or data.

# ### Real-life example

# Think about a person:

# - At home → Mother
# - At school → Teacher
# - At a bank → Customer

# One person, different roles.

# Similarly, in Python, one method can behave differently for different objects.

# ## 2. Why do we need polymorphism?

# Suppose we have three animals:

# - Dog → Bark
# - Cat → Meow
# - Cow → Moo

# Without polymorphism, we might create different method names for every animal.

# With polymorphism, we can use the same method name 'sound()' for all animals.

# ## 3. Polymorphism using Method Overriding


# class Animal:    def sound(self):        print("Animal makes sound")class Dog(Animal):    def sound(self):        print("Dog barks")class Cat(Animal):    def sound(self):        print("Cat meows")class Cow(Animal):    def sound(self):        print("Cow moos")a = Dog()b = Cat()c = Cow()a.sound()b.sound()c.sound()


# Output:


# Dog barks
# Cat meows
# Cow moos


# Explanation:

# 1. Animal has a method called 'sound()'.
# 2. Dog inherits Animal and overrides 'sound()'.
# 3. Cat inherits Animal and overrides 'sound()'.
# 4. Cow inherits Animal and overrides 'sound()'.
# 5. Each object executes its own version of 'sound()'.

# This is polymorphism through method overriding.

# ## 4. Polymorphism using a Common Function

# This is an important example.

# '
# class Dog:    def sound(self):        print("Dog barks")class Cat:    def sound(self):        print("Cat meows")class Cow:    def sound(self):        print("Cow moos")def animal_sound(obj):    obj.sound()d = Dog()c = Cat()co = Cow()animal_sound(d)animal_sound(c)animal_sound(co)
# '

# Output:

# '
# Dog barks
# Cat meows
# Cow moos
# '

# Notice:

# - We created only one function: 'animal_sound()'.
# - We passed different objects.
# - The same function works with all three objects.

# This is also called Duck Typing in Python.

# ## 5. Polymorphism using Built-in Functions

# Python built-in functions can also behave differently depending on the object.

# ### Example 1:&#x20;'len()'

# '
# print(len("Krishna"))print(len([10, 20, 30]))print(len((10, 20, 30, 40)))
# '

# Output:

# '
# 7
# 3
# 4
# '

# The same 'len()' function calculates the length of different data types.

# ### Example 2:&#x20;'+'&#x20;operator

# '
# print(10 + 20)print("Hello " + "Krishna")print([10, 20] + [30, 40])
# '

# Output:

# '
# 30
# Hello Krishna
# [10, 20, 30, 40]
# '

# The same '+' operator performs different operations.

# ## 6. Polymorphism using Operator Overloading

# Operator overloading means giving special behavior to operators using magic methods.

# Example: '+' uses '__add__()'.

# '
# class Student:    def __init__(self, marks):        self.marks = marks    def __add__(self, other):        return self.marks + other.markss1 = Student(80)s2 = Student(90)print(s1 + s2)
# '

# Output:

# '
# 170
# '

# Here:

# - 's1 + s2' calls 's1.__add__(s2)'.
# - 'self' represents s1.
# - 'other' represents s2.
# - We return the total marks.

# ## 7. Types of Polymorphism in Python

# | Type                           | Meaning                                       |
# | ------------------------------ | --------------------------------------------- |
# | Method Overriding              | Child class changes parent method behavior    |
# | Duck Typing                    | Same method works with different objects      |
# | Operator Overloading           | Same operator performs different operations   |
# | Built-in Function Polymorphism | Same function works with different data types |

# *Note: Python does not support traditional compile-time method overloading by defining multiple methods with the same name. It can be simulated using default arguments or '*args'.*

# # 8. Practice Programs (Basic to Advanced)

# Ask students to solve these programs after teaching the concepts.

# Beginner  1 to 10

# 1. Create a 'Dog' and 'Cat' class with the same 'sound()' method.
# 2. Create a 'Teacher' and 'Student' class with a 'display()' method.
# 3. Create a 'Car' and 'Bike' class with a 'start()' method.
# 4. Create a 'Circle' and 'Rectangle' class with an 'area()' method.
# 5. Create a 'Father' and 'Son' class with an 'activity()' method.
# 6. Create three classes: 'Python', 'Java', and 'C'. Each should have a 'language()' method.
# 7. Create 'Manager' and 'Developer' classes with a 'work()' method.
# 8. Create 'UPI' and 'Cash' classes with a 'payment()' method.
# 9. Create 'Lion', 'Tiger', and 'Elephant' classes with a 'sound()' method.
# 10. Pass different objects to one common function and call their methods.

# Intermediate  11 to 20

# 11. Create a common 'calculate()' method for Addition and Multiplication classes.
# 12. Create different classes with a 'salary()' method.
# 13. Create a common 'discount()' method for Gold and Silver customers.
# 14. Use 'len()' with strings, lists, tuples and dictionaries.
# 15. Demonstrate '+' with integers, strings and lists.
# 16. Create a 'Shape' class and override 'area()' in Circle, Square and Rectangle.
# 17. Create a 'Vehicle' class and override 'speed()' in Car, Bike and Bus.
# 18. Create a common 'login()' method for Admin, Teacher and Student.
# 19. Create different payment classes with a common 'pay()' method.
# 20. Create a Student class and overload the '+' operator to add two students' marks.

# Advanced  21 to 25

# 21. Create a Shopping Cart class and overload '+' to combine two carts.
# 22. Create a Book class and overload '==' to compare book prices.
# 23. Create a Bank Account class and overload '+' to combine balances.
# 24. Create a University system using polymorphism for Student, Professor and Staff.
# 25. Create a complete Hospital Management System using polymorphism for Doctor, Nurse and Receptionist.

# ## 9. Quick Revision Questions

# 1. What is polymorphism?
# 2. What does poly mean?
# 3. What does morph mean?
# 4. What is method overriding?
# 5. What is duck typing?
# 6. What is operator overloading?
# 7. Which magic method is used for the '+' operator?
# 8. Can different classes have the same method name?
# 9. What is the difference between inheritance and polymorphism?
# 10. Give three real-life examples of polymorphism.

# Teaching tip: Teach students in this order:

# 1. Method overriding (revise inheritance).
# 2. Common function with different objects.
# 3. Duck typing.
# 4. Built-in function polymorphism.
# 5. Operator overloading.

# # EASY

# # Q1. Create Dog and Cat classes with the same sound() method.
# # Demonstrate polymorphism using objects.

# class Dog:
#     def sound(self):
#         print("Dog barks")


# class Cat:
#     def sound(self):
#         print("Cat meows")


# d = Dog()
# c = Cat()

# d.sound()
# c.sound()


# # ============================================================
# # Q2. Create Teacher and Student classes with display() method.
# # Both classes should display different information.

# class Teacher:
#     def display(self):
#         print("I am a Teacher")


# class Student:
#     def display(self):
#         print("I am a Student")


# t = Teacher()
# s = Student()

# t.display()
# s.display()


# # ============================================================
# # Q3. Create Car and Bike classes with start() method.

# class Car:
#     def start(self):
#         print("Car starts with a key")


# class Bike:
#     def start(self):
#         print("Bike starts with a button")


# c = Car()
# b = Bike()

# c.start()
# b.start()


# # ============================================================
# # Q4. Create Circle and Rectangle classes with area() method.

# class Circle:
#     def area(self):
#         r = 5
#         print("Circle Area:", 3.14 * r * r)


# class Rectangle:
#     def area(self):
#         l = 10
#         w = 5
#         print("Rectangle Area:", l * w)


# c = Circle()
# r = Rectangle()

# c.area()
# r.area()


# # ============================================================
# # Q5. Create Father and Son classes with activity() method.

# class Father:
#     def activity(self):
#         print("Father goes to office")


# class Son:
#     def activity(self):
#         print("Son goes to school")


# f = Father()
# s = Son()

# f.activity()
# s.activity()


# # ============================================================
# # Q6. Create Python, Java and C classes with language() method.

# class Python:
#     def language(self):
#         print("Python is easy")


# class Java:
#     def language(self):
#         print("Java is object oriented")


# class C:
#     def language(self):
#         print("C is a procedural language")


# p = Python()
# j = Java()
# c = C()

# p.language()
# j.language()
# c.language()


# # ============================================================
# # Q7. Create Manager and Developer classes with work() method.

# class Manager:
#     def work(self):
#         print("Manager manages the team")


# class Developer:
#     def work(self):
#         print("Developer writes code")


# m = Manager()
# d = Developer()

# m.work()
# d.work()


# # ============================================================
# # Q8. Create UPI and Cash classes with payment() method.

# class UPI:
#     def payment(self):
#         print("Payment through UPI")


# class Cash:
#     def payment(self):
#         print("Payment through Cash")


# u = UPI()
# c = Cash()

# u.payment()
# c.payment()


# # ============================================================
# # Q9. Create Lion, Tiger and Elephant classes with sound() method.

# class Lion:
#     def sound(self):
#         print("Lion roars")


# class Tiger:
#     def sound(self):
#         print("Tiger growls")


# class Elephant:
#     def sound(self):
#         print("Elephant trumpets")


# l = Lion()
# t = Tiger()
# e = Elephant()

# l.sound()
# t.sound()
# e.sound()


# # ============================================================
# # Q10. Create a common function to call different object methods.

# class Teacher:
#     def display(self):
#         print("Teacher details")


# class Student:
#     def display(self):
#         print("Student details")


# class Principal:
#     def display(self):
#         print("Principal details")


# def show_details(obj):
#     obj.display()


# show_details(Teacher())
# show_details(Student())
# show_details(Principal())


# # ============================================================
# # INTERMEDIATE LEVEL (11 TO 20)
# # ============================================================


# # Q11. Create Addition and Multiplication classes.
# # Both should have calculate() methods.

# class Addition:
#     def calculate(self, a, b):
#         print("Addition:", a + b)


# class Multiplication:
#     def calculate(self, a, b):
#         print("Multiplication:", a * b)


# a = Addition()
# m = Multiplication()

# a.calculate(10, 20)
# m.calculate(10, 20)


# # ============================================================
# # Q12. Create different employee classes with salary() method.

# class Manager:
#     def salary(self):
#         print("Manager Salary: 80000")


# class Developer:
#     def salary(self):
#         print("Developer Salary: 50000")


# class Tester:
#     def salary(self):
#         print("Tester Salary: 35000")


# employees = [Manager(), Developer(), Tester()]

# for emp in employees:
#     emp.salary()


# # ============================================================
# # Q13. Create Gold and Silver customer classes.
# # Both should calculate discount differently.

# class GoldCustomer:
#     def discount(self, amount):
#         print("Gold Discount:", amount * 0.20)


# class SilverCustomer:
#     def discount(self, amount):
#         print("Silver Discount:", amount * 0.10)


# g = GoldCustomer()
# s = SilverCustomer()

# g.discount(1000)
# s.discount(1000)


# # ============================================================
# # Q14. Demonstrate len() with different data types.

# name = "Royal"
# numbers = [10, 20, 30, 40]
# marks = (80, 90, 70)
# student = {"name": "Raghav", "age": 20}

# print(len(name))
# print(len(numbers))
# print(len(marks))
# print(len(student))


# # ============================================================
# # Q15. Demonstrate + operator with different data types.

# print(10 + 20)

# print("Hello " + "Krishna")

# print([10, 20] + [30, 40])


# # ============================================================
# # Q16. Create Shape class and override area() method.

# class Shape:
#     def area(self):
#         print("Area of shape")


# class Circle(Shape):
#     def area(self):
#         r = 5
#         print("Circle Area:", 3.14 * r * r)


# class Square(Shape):
#     def area(self):
#         side = 5
#         print("Square Area:", side * side)


# class Rectangle(Shape):
#     def area(self):
#         l = 10
#         w = 5
#         print("Rectangle Area:", l * w)


# shapes = [Circle(), Square(), Rectangle()]

# for shape in shapes:
#     shape.area()


# # ============================================================
# # Q17. Create Vehicle class and override speed() method.

# class Vehicle:
#     def speed(self):
#         print("Vehicle speed")


# class Car(Vehicle):
#     def speed(self):
#         print("Car speed: 120 km/h")


# class Bike(Vehicle):
#     def speed(self):
#         print("Bike speed: 100 km/h")


# class Bus(Vehicle):
#     def speed(self):
#         print("Bus speed: 80 km/h")


# vehicles = [Car(), Bike(), Bus()]

# for v in vehicles:
#     v.speed()


# # ============================================================
# # Q18. Create Admin, Teacher and Student classes.
# # Each class should have a login() method.

# class Admin:
#     def login(self):
#         print("Admin Login Successful")


# class Teacher:
#     def login(self):
#         print("Teacher Login Successful")


# class Student:
#     def login(self):
#         print("Student Login Successful")


# users = [Admin(), Teacher(), Student()]

# for user in users:
#     user.login()

# # Q19. Create different payment classes with pay() method.

# class CreditCard:
#     def pay(self, amount):
#         print("Credit Card Payment:", amount)


# class UPI:
#     def pay(self, amount):
#         print("UPI Payment:", amount)


# class NetBanking:
#     def pay(self, amount):
#         print("Net Banking Payment:", amount)


# payments = [CreditCard(), UPI(), NetBanking()]

# for p in payments:
#     p.pay(500)


# # ============================================================
# # Q20. Create Student class and overload + operator.
# # Add marks of two students.

# class Student:
#     def __init__(self, marks):
#         self.marks = marks

#     def __add__(self, other):
#         return self.marks + other.marks


# s1 = Student(80)
# s2 = Student(90)

# print("Total Marks:", s1 + s2)


# # ============================================================
# # ADVANCED LEVEL (21 TO 25)
# # ============================================================


# # Q21. Create ShoppingCart class and overload + operator.
# # Combine two shopping carts.

# class ShoppingCart:
#     def __init__(self, items):
#         self.items = items

#     def __add__(self, other):
#         return ShoppingCart(self.items + other.items)


# cart1 = ShoppingCart(["Laptop", "Mouse"])
# cart2 = ShoppingCart(["Keyboard", "Monitor"])

# cart3 = cart1 + cart2

# print("Shopping Cart:", cart3.items)


# # ============================================================
# # Q22. Create Book class and overload == operator.
# # Compare two book prices.

# class Book:
#     def __init__(self, price):
#         self.price = price

#     def __eq__(self, other):
#         return self.price == other.price


# b1 = Book(500)
# b2 = Book(500)
# b3 = Book(700)

# print(b1 == b2)
# print(b1 == b3)


# # ============================================================
# # Q23. Create BankAccount class and overload + operator.
# # Add balances of two accounts.

# class BankAccount:
#     def __init__(self, balance):
#         self.balance = balance

#     def __add__(self, other):
#         return self.balance + other.balance


# a1 = BankAccount(10000)
# a2 = BankAccount(20000)

# print("Total Balance:", a1 + a2)


# # ============================================================
# # Q24. Create University system using polymorphism.
# # Student, Professor and Staff should have display() method.

# class UniversityMember:
#     def display(self):
#         print("University Member")


# class Student(UniversityMember):
#     def display(self):
#         print("Student studies in university")


# class Professor(UniversityMember):
#     def display(self):
#         print("Professor teaches students")


# class Staff(UniversityMember):
#     def display(self):
#         print("Staff manages university work")


# members = [Student(), Professor(), Staff()]

# for member in members:
#     member.display()


# # ============================================================
# # Q25. Create Hospital Management System using polymorphism.
# # Doctor, Nurse and Receptionist should have work() method.

# class Hospital:
#     def work(self):
#         print("Hospital employee works")


# class Doctor(Hospital):
#     def work(self):
#         print("Doctor treats patients")


# class Nurse(Hospital):
#     def work(self):
#         print("Nurse takes care of patients")


# class Receptionist(Hospital):
#     def work(self):
#         print("Receptionist manages appointments")


# employees = [Doctor(), Nurse(), Receptionist()]

# for emp in employees:
#     emp.work()

