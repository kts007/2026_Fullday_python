

# # 1. What is Python?

# Python is a high-level, interpreted, general-purpose programming language.

# In simple words:

# > Python is a programming language that allows us to give instructions to a computer.

# For example:

# python
# print("Hello World")


# This tells Python:

# > Display 'Hello World' on the screen.

# ### Why is Python popular?

# Python is:

# * Easy to learn
# * Easy to read
# * Easy to write
# * Free and open source
# * Used in many fields
# * Has a large number of libraries

# ### Where is Python used?

# Python is used for:


# Web Development
#         ↓
# Data Science
#         ↓
# Artificial Intelligence
#         ↓
# Machine Learning
#         ↓
# Automation
#         ↓
# Game Development
#         ↓
# Desktop Applications
#         ↓
# Data Analysis
#         ↓
# Cybersecurity



# # 2. Python Features

# ## 2.1 Easy to Learn

# Python syntax is relatively simple.

# For example:

# python
# print("Hello")


# Compared with many languages, Python requires less syntax for simple tasks.


# ## 2.2 High-Level Language

# Python is a high-level programming language.

# This means programmers don't normally have to deal directly with low-level computer instructions such as memory addresses and machine instructions.


# ## 2.3 Interpreted

# Python programs are executed by the Python interpreter.

# For example:

# python
# print("Hello")
# print("Welcome")


# Python executes the instructions as the program runs.


# ## 2.4 Cross-Platform

# Python can run on different operating systems.

# For example:


# Windows
# Linux
# macOS



# ## 2.5 Open Source

# Python is freely available.

# You can install and use it without purchasing a programming-language license.


# # 3. Python Installation

# After installing Python, open Command Prompt or Terminal.

# Check the version:

# bash
# python --version


# You may get something similar to:


# Python 3.x.x


# On some systems:

# bash
# py --version



# # 4. Creating Your First Python File

# Create a file:


# first.py


# The '.py' extension represents a Python source file.

# Write:

# python
# print("Hello World")


# Save the file.

# Run:

# bash
# python first.py


# Output:


# Hello World



# # 5. Python Program Structure

# Consider:

# python
# print("Hello World")


# Here:


# print


# is a built-in Python function.


# ("Hello World")


# contains the value passed to the function.

# So:

# python
# print("Hello World")


# means:

# > Call the 'print()' function and display '"Hello World"'.


# # 6. Your First Program

# python
# print("Hello World")


# ### Output


# Hello World


# Another example:

# python
# print("Welcome to Python")


# Output:


# Welcome to Python


# Multiple statements:

# python
# print("Hello")
# print("Welcome")
# print("Python")


# Output:


# Hello
# Welcome
# Python


# Python normally executes statements from top to bottom.


# # 7. 'print()' Function

# 'print()' is used to display information on the screen.

# Example:

# python
# print("Hello")
# print("Python")
# print(100)


# Output:


# Hello
# Python
# 100



# ## Printing Multiple Values

# python
# name = "Rahul"
# age = 20

# print(name, age)


# Output:


# Rahul 20


# Another example:

# python
# name = "Rahul"
# city = "Ahmedabad"

# print(name, city)


# Output:


# Rahul Ahmedabad



# # 8. Printing Calculations

# Python can perform calculations inside 'print()'.

# python
# print(10 + 20)


# Output:


# 30


# Example:

# python
# print(10 - 5)
# print(10 * 5)
# print(10 / 5)


# Output:


# 5
# 50
# 2.0



# # 9. Comments

# A comment is a note written inside the program for programmers.

# Python does not execute the comment.

# Use '#'.

# python
# # This is a comment

# print("Hello")


# Only this executes:

# python
# print("Hello")



# ## Why use comments?

# Comments help explain code.

# python
# # Store student's age
# age = 20


# Another example:

# python
# # Calculate total marks
# total = 80 + 90 + 70



# # 10. Variables

# A variable is a name used to store a value.

# Example:

# python
# name = "Rahul"


# Here:


# name  → variable
# "Rahul" → value
# = → assignment operator


# Think of a variable as a labelled box.


# name
#  ↓
# "Rahul"



# ## More Examples

# python
# age = 20
# marks = 85
# city = "Ahmedabad"


# We can print them:

# python
# print(age)
# print(marks)
# print(city)


# Output:


# 20
# 85
# Ahmedabad



# # 11. Changing a Variable

# A variable's value can change.

# python
# age = 20

# print(age)

# age = 21

# print(age)


# Output:


# 20
# 21


# The variable 'age' first stores '20'.

# Later it stores '21'.


# # 12. Variable Naming Rules

# Valid examples:

# python
# name = "Rahul"
# age = 20
# student_name = "Amit"
# total_marks = 450


# ### Rules

# A variable name:

# * Can contain letters
# * Can contain numbers
# * Can contain '_'
# * Cannot start with a number
# * Cannot contain spaces
# * Should not use Python keywords

# ### Correct

# python
# student_name = "Amit"
# student1 = "Rahul"
# total_marks = 500


# ### Incorrect

# python
# 1student = "Amit"


# Cannot start with a number.

# python
# student name = "Amit"


# Cannot contain a space.

# Use:

# python
# student_name = "Amit"



# # 13. Data Types

# A data type tells us what kind of value is stored.

# In the first session, understand these four:


# str
# int
# float
# bool



# # 14. String – 'str'

# A string represents .

# python
# name = "Rahul"
# city = "Ahmedabad"
# course = "Python"


# Strings are generally written inside quotes.

# python
# "Hello"


# or:

# python
# 'Hello'


# Example:

# python
# name = "Rahul"

# print(name)


# Output:


# Rahul



# # 15. Integer – 'int'

# An integer is a whole number.

# Examples:

# python
# age = 20
# marks = 90
# quantity = 5


# There is no decimal part.


# 10
# 20
# 50
# 100



# # 16. Float – 'float'

# A float represents a number containing a decimal part.

# python
# price = 99.50
# height = 5.8
# percentage = 85.5



# # 17. Boolean – 'bool'

# Boolean has two possible values:

# python
# True
# False


# Example:

# python
# is_student = True


# Another:

# python
# is_logged_in = False


# Remember that Python uses capital letters:

# python
# True
# False



# # 18. 'type()' Function

# 'type()' tells us the datatype of a value.

# Example:

# python
# name = "Rahul"

# print(type(name))


# Output:


# <class 'str'>


# Example:

# python
# age = 20

# print(type(age))


# Output:


# <class 'int'>


# Example:

# python
# marks = 85.5

# print(type(marks))


# Output:


# <class 'float'>


# Example:

# python
# passed = True

# print(type(passed))


# Output:


# <class 'bool'>



# # 19. Complete Data Type Example

# python
# name = "Rahul"
# age = 20
# marks = 85.5
# passed = True

# print(name)
# print(age)
# print(marks)
# print(passed)

# print(type(name))
# print(type(age))
# print(type(marks))
# print(type(passed))



# # 20. Taking Input from the User

# So far we have written values ourselves.

# python
# name = "Rahul"


# But what if the user should enter the name?

# Use:

# python
# input()


# Example:

# python
# name = input("Enter your name: ")

# print(name)


# If the user enters:


# Amit


# Output:


# Amit



# # 21. How 'input()' Works

# Consider:

# python
# name = input("Enter your name: ")


# Step 1:

# Python displays:


# Enter your name:


# Step 2:

# User enters:


# Rahul


# Step 3:

# Python stores it in:


# name


# So:


# name → "Rahul"



# # 22. Important Rule of 'input()'

# By default, 'input()' returns a string.

# Example:

# python
# age = input("Enter your age: ")

# print(type(age))


# If user enters:


# 20


# The datatype is still:


# str


# not:


# int


# This is very important.


# # 23. Why Type Conversion is Needed

# Suppose:

# python
# a = input("Enter first number: ")
# b = input("Enter second number: ")

# print(a + b)


# User enters:


# 10
# 20


# Output will be:


# 1020


# Why?

# Because:


# "10" + "20"


# means joining two strings.


# # 24. 'int()' Type Conversion

# Convert string to integer:

# python
# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))

# print(a + b)


# Now if the user enters:


# 10
# 20


# Output:


# 30



# # 25. 'float()' Conversion

# For decimal values:

# python
# price = float(input("Enter price: "))

# print(price)


# User:


# 99.50


# Python stores it as a float.


# # 26. 'str()' Conversion

# Convert a value to string:

# python
# age = 20

# age_ = str(age)

# print(type(age_))


# Output:


# <class 'str'>



# # 27. Basic Type Conversion Summary

# python
# int()


# String/number → integer

# python
# float()


# Value → decimal number

# python
# str()


# Value → string

# python
# bool()


# Value → Boolean


# # 28. Arithmetic Operators

# Python supports mathematical operators.

# | Operator | Meaning        | Example   |
# |-- |-- | |
# | '+'      | Addition       | '10 + 5'  |
# | '-'      | Subtraction    | '10 - 5'  |
# | '*'      | Multiplication | '10 * 5'  |
# | '/'      | Division       | '10 / 5'  |
# | '//'     | Floor division | '10 // 3' |
# | '%'      | Remainder      | '10 % 3'  |
# | '     | Power          | '2  3'  |


# # 29. Addition

# python
# a = 10
# b = 20

# result = a + b

# print(result)


# Output:


# 30



# # 30. Subtraction

# python
# a = 20
# b = 10

# print(a - b)


# Output:


# 10



# # 31. Multiplication

# python
# a = 10
# b = 5

# print(a * b)


# Output:


# 50



# # 32. Division

# python
# a = 10
# b = 2

# print(a / b)


# Output:


# 5.0


# Notice that '/' normally produces a floating-point result.


# # 33. Floor Division

# python
# print(10 // 3)


# Output:


# 3


# Normal division:

# python
# print(10 / 3)


# Output:


# 3.3333333333333335



# # 34. Modulus '%'

# The '%' operator gives the remainder.

# python
# print(10 % 3)


# Output:


# 1


# Because:


# 10 ÷ 3

# 3 × 3 = 9
# remainder = 1


# Another example:

# python
# print(20 % 5)


# Output:


# 0



# # 35. Power Operator

# python
# print(2  3)


# Output:


# 8


# Because:


# 2 × 2 × 2 = 8



# # 36. Assignment Operator

# The '=' symbol is used to assign a value.

# python
# age = 20


# It means:

# > Store '20' in 'age'.

# It does not mean mathematical equality.

# Example:

# python
# x = 10
# x = x + 5

# print(x)


# Output:


# 15



# # 37. Combining Input + Variables + Operators

# Now we can make a real program.

# ## Add Two Numbers

# python
# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))

# result = a + b

# print("Addition =", result)


# Example:


# Enter first number: 10
# Enter second number: 20
# Addition = 30



# # 38. Calculator Program

# python
# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))

# print("Addition =", a + b)
# print("Subtraction =", a - b)
# print("Multiplication =", a * b)
# print("Division =", a / b)


# Example:


# Enter first number: 20
# Enter second number: 5

# Addition = 25
# Subtraction = 15
# Multiplication = 100
# Division = 4.0



# # 39. Student Information Program

# python
# name = input("Enter student name: ")
# age = int(input("Enter age: "))
# marks = float(input("Enter marks: "))

# print("Student Name =", name)
# print("Age =", age)
# print("Marks =", marks)



# # 40. Area of Rectangle

# Formula:


# Area = Length × Width


# Program:

# python
# length = float(input("Enter length: "))
# width = float(input("Enter width: "))

# area = length * width

# print("Area =", area)


# Example:


# Enter length: 10
# Enter width: 5
# Area = 50.0



# # 41. Simple Interest

# Formula:


# SI = (P × R × T) / 100


# Program:

# python
# p = float(input("Enter principal: "))
# r = float(input("Enter rate: "))
# t = float(input("Enter time: "))

# si = (p * r * t) / 100

# print("Simple Interest =", si)



# # 42. Average of Three Numbers

# python
# a = float(input("Enter first number: "))
# b = float(input("Enter second number: "))
# c = float(input("Enter third number: "))

# total = a + b + c
# average = total / 3

# print("Total =", total)
# print("Average =", average)



# # 43. Celsius to Fahrenheit

# Formula:


# F = (C × 9/5) + 32


# Program:

# python
# c = float(input("Enter temperature in Celsius: "))

# f = (c * 9 / 5) + 32

# print("Fahrenheit =", f)



# # 44. Multiple Variables

# Python allows:

# python
# name, age, city = "Rahul", 20, "Ahmedabad"


# Then:

# python
# print(name)
# print(age)
# print(city)


# For beginners, however, initially prefer:

# python
# name = "Rahul"
# age = 20
# city = "Ahmedabad"


# because it is easier to understand.


# # 45. Basic String Operations

# Strings can be combined.

# python
# first_name = "Rahul"
# last_name = "Shah"

# full_name = first_name + " " + last_name

# print(full_name)


# Output:


# Rahul Shah



# # 46. String Repetition

# python
# print("Hello " * 3)


# Output:


# Hello Hello Hello



# # 47. Basic 'len()'

# 'len()' gives the number of characters in a string.

# python
# name = "Rahul"

# print(len(name))


# Output:


# 5


# For now, students only need to understand the basic purpose of 'len()'.


# # 48. Important Beginner Difference

# ### String

# python
# age = "20"


# This is .

# ### Integer

# python
# age = 20


# This is a number.

# They look similar but have different datatypes.

# python
# print(type("20"))
# print(type(20))


# Output:


# <class 'str'>
# <class 'int'>



# # 49. Common Beginner Mistakes

# ## Mistake 1

# python
# print(Hello)


# Python thinks 'Hello' is a variable.

# Correct:

# python
# print("Hello")



# ## Mistake 2

# python
# age = input("Enter age: ")

# print(age + 5)


# This causes a type problem because 'age' is a string.

# Correct:

# python
# age = int(input("Enter age: "))

# print(age + 5)



# ## Mistake 3

# python
# student name = "Rahul"


# Incorrect because variable names cannot contain spaces.

# Correct:

# python
# student_name = "Rahul"



# ## Mistake 4

# python
# 1name = "Rahul"


# Incorrect because a variable cannot start with a number.

# Correct:

# python
# name1 = "Rahul"



# # 50. First Session Mini Project

# ## 🧮 Student Marks Calculator

# ### Problem

# Create a Python program that asks the user for:

# * Student name
# * English marks
# * Maths marks
# * Science marks

# Calculate:

# * Total marks
# * Average marks

# Display all information.

# ### Solution

# python
# name = input("Enter student name: ")

# english = float(input("Enter English marks: "))
# maths = float(input("Enter Maths marks: "))
# science = float(input("Enter Science marks: "))

# total = english + maths + science
# average = total / 3

# print()
# print(-- Student Result--")

# print("Name =", name)
# print("English =", english)
# print("Maths =", maths)
# print("Science =", science)

# print("Total =", total)
# print("Average =", average)



# # 📝 First Session Practice Set

# ## Level 1 – Very Basic

# ### Q1

# Print:


# Hello Python


# ### Q2

# Create variables for:


# Name
# Age
# City


# and display them.

# ### Q3

# Create two numbers and display their addition.

# ### Q4

# Create two numbers and display their subtraction.

# ### Q5

# Create two numbers and display their multiplication.


# # Level 2 – Input

# ### Q6

# Take the user's name and print:


# Hello Rahul


# ### Q7

# Take two integers and calculate their sum.

# ### Q8

# Take two integers and calculate their product.

# ### Q9

# Take length and width and calculate rectangle area.

# ### Q10

# Take three numbers and calculate their average.


# # Level 3 – Practical

# ### Q11 – Student Details

# Take:


# Name
# Age
# Course
# Marks


# and display them.

# ### Q12 – Salary

# Take:

# Basic Salary


# Calculate:


# Annual Salary = Monthly Salary × 12


# ### Q13 – Shopping

# Take:


# Product price
# Quantity


# Calculate:


# Total = Price × Quantity


# ### Q14 – Simple Interest

# Take:


# Principal
# Rate
# Time


# Calculate simple interest.

# ### Q15 – Temperature

# Take Celsius and convert it to Fahrenheit.


# # What Students Should Know After Session 1

# By the end of the first session, students should understand:


# Python
#   ↓
# Python Program
#   ↓
# print()
#   ↓
# Comments
#   ↓
# Variables
#   ↓
# Data Types
#   ↓
# type()
#   ↓
# input()
#   ↓
# Type Conversion
#   ↓
# Arithmetic Operators
#   ↓
# Simple Calculations
#   ↓
# Small Programs
