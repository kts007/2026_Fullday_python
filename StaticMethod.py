
class Student:
    
    uniName = "Royal Techno soft"
    
    def __init__(self):
        self.name = "Royal"
    
    @staticmethod
    def result(a,b):
        print("Static Result method")
        print(a)
        print(b)

    @classmethod
    def display(obj,newStudent):
        print("My College is there")
        obj.uniName = newStudent
    
    def myData(self):
        print(self.uniName)
        
# Student.result(20,10)

Student.display("Google Uni")
# Student.uniName = "Myname"
print(Student.uniName)

obj= Student()
obj.myData()


# 1. Create a Calculator class with static methods for addition, subtraction, multiplication, and division. Accept two numbers as parameters and return the result of each operation. Handle division by zero without crashing the program. Call all methods directly using the class name without creating an object.


class Calculator:

    # Static method for addition
    @staticmethod
    def addition(a, b):
        return a + b

    # Static method for subtraction
    @staticmethod
    def subtraction(a, b):
        return a - b

    # Static method for multiplication
    @staticmethod
    def multiplication(a, b):
        return a * b

    # Static method for division
    @staticmethod
    def division(a, b):

        if b == 0:
            return "Cannot divide by zero"

        return a / b


# Calling methods directly using class name

num1 = 20
num2 = 10

print("First Number:", num1)
print("Second Number:", num2)

print("Addition:", Calculator.addition(num1, num2))

print("Subtraction:", Calculator.subtraction(num1, num2))

print("Multiplication:", Calculator.multiplication(num1, num2))

print("Division:", Calculator.division(num1, num2))

print("----------------------------")

# Testing division by zero

print("Division by Zero:", Calculator.division(20, 0))


# Create a Product class with a static method to calculate GST. Accept product price and GST percentage as parameters. Return the GST amount and final product price. Test different products with GST rates of 5%, 12%, and 18%. Display the original price, GST amount, and final price for every product.


class Product:

    # Static method to calculate GST
    @staticmethod
    def calculate_gst(price, gst_percentage):

        gst_amount = price * gst_percentage / 100

        final_price = price + gst_amount

        return gst_amount, final_price


# product 1
price1 = 1000
gst1 = 5

gst_amount, final_price = Product.calculate_gst(price1, gst1)

print("Product 1")
print("Original Price:", price1)
print("GST Percentage:", gst1, "%")
print("GST Amount:", gst_amount)
print("Final Price:", final_price)

print("------------------------")

# product 2
price2 = 2000
gst2 = 12

gst_amount, final_price = Product.calculate_gst(price2, gst2)

print("Product 2")
print("Original Price:", price2)
print("GST Percentage:", gst2, "%")
print("GST Amount:", gst_amount)
print("Final Price:", final_price)

print("------------------------")

# product 3
price3 = 5000
gst3 = 18

gst_amount, final_price = Product.calculate_gst(price3, gst3)

print("Product 3")
print("Original Price:", price3)
print("GST Percentage:", gst3, "%")
print("GST Amount:", gst_amount)
print("Final Price:", final_price)


# Create a Temperature class with static methods to convert Celsius into Fahrenheit and Fahrenheit into Celsius. Accept temperature values as parameters and return converted values. Use the appropriate mathematical formulas and test the methods with positive, negative, and decimal temperature values.