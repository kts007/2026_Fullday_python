class User:
    def __init__(self):
        # pass
        self.name = "Radha"
    def display(self,name=None,age=0):
        
        if age == 0:
            print("-->Name : ",self.name)
        else:
            print("-->Name : ",self.name)
            print("-->Age : ",age)
            
            
    
    # def display(self,age=99):
    #     print("-->Name : ",self.name)
    #     print("Age : ",age)
    
    # *args
    def add(self,*args):
        sum  = 0
        for n in args:
            sum += n
        print("Sum : ",sum)
        
obj = User()
# obj.add(11,22,33,44,55,66,77)
obj.display("Raghav")
obj.display("Shaym",77)


# ==========================================
# PYTHON METHOD OVERLOADING PRACTICE
# BASIC TO MEDIUM LEVEL
# ==========================================


# Q1. Create add() method to add 2 or 3 numbers.


# Q2. Create multiply() method to multiply 2 or 3 numbers.


# Q3. Create calculate() method to calculate square
#     or rectangle area.


# Q4. Create display() method to display name
#     with or without age.


# Q5. Create greet() method to greet one or two persons.


# Q6. Create total() method to calculate total
#     of any number of prices using *args.


# Q7. Create maximum() method to find maximum
#     from 2, 3 or 4 numbers.


# Q8. Create power() method.
#     If only one number is passed, calculate square.
#     If two numbers are passed, calculate power.


# Q9. Create bill() method to calculate shopping bill
#     with or without discount.


# Q10. Create calculate() method to calculate
#      simple interest with default time = 1 year.


# Q11. Create student() method to display
#      name, age and city using default arguments.


# Q12. Create average() method to calculate average
#      of 2, 3 or any number of values.


# Q13. Create volume() method to calculate volume
#      of cube or cuboid.


# Q14. Create salary() method to calculate salary
#      with or without bonus.


# Q15. Create concatenate() method to join
#      2, 3 or more strings using *args.


# Q16. Create discount() method to calculate
#      discount with default discount percentage = 10.


# Q17. Create find() method to calculate
#      factorial of a number or sum of two numbers
#      based on the number of arguments.


# Q18. Create employee() method to display
#      employee details with optional department.


# Q19. Create calculate() method to calculate
#      GST on one or more product prices using *args.


# Q20. Create calculator() method to perform
#      addition, subtraction or multiplication
#      based on the supplied operator.

# Q21. Create subtract() method to subtract
#      2, 3 or 4 numbers.


# Q22. Create divide() method to divide
#      two numbers or perform division with 3 numbers.


# Q23. Create area() method to calculate
#      area of circle, square or triangle.


# Q24. Create perimeter() method to calculate
#      perimeter of square or rectangle.


# Q25. Create message() method to display
#      a simple message or a message with a name.


# Q26. Create full_name() method to join
#      first name, middle name and last name.
#      Middle name should be optional.


# Q27. Create interest() method to calculate
#      simple interest with default rate = 5
#      and default time = 1 year.


# Q28. Create result() method to display
#      student result using name and marks.
#      If marks are not supplied, display "Marks Not Available".


# Q29. Create count() method to count
#      characters in one or more strings using *args.


# Q30. Create minimum() method to find
#      minimum value from 2, 3, 4 or 5 numbers.


# Q31. Create product() method to calculate
#      product of any number of values using *args.


# Q32. Create employee_salary() method to calculate
#      monthly or yearly salary based on arguments.


# Q33. Create temperature() method to convert
#      Celsius to Fahrenheit or Fahrenheit to Celsius
#      based on the supplied choice.


# Q34. Create percentage() method to calculate
#      percentage of 3, 4 or 5 subjects.


# Q35. Create welcome() method to display
#      welcome message with name and city.
#      City should be optional.


# Q36. Create power() method to calculate
#      square, cube or power of a number based
#      on the number of arguments.


# Q37. Create shipping() method to calculate
#      delivery charges.
#      If order amount is above 1000, delivery is free.
#      Otherwise, charge 50.


# Q38. Create deposit() method to calculate
#      bank balance after depositing one or more
#      amounts using *args.


# Q39. Create withdraw() method to withdraw
#      one or more amounts from the bank balance.
#      Check whether sufficient balance is available.


# Q40. Create discount_bill() method to calculate
#      final shopping bill with default discount = 5%.
#      Allow the user to supply a different discount.


# Q41. Create rectangle() method to calculate
#      area or perimeter based on the supplied choice.


# Q42. Create login() method to check username
#      with or without password.
#      Password should be optional.


# Q43. Create order() method to calculate
#      total order amount for one or more products
#      using *args.


# Q44. Create attendance() method to calculate
#      attendance percentage using present days
#      and total working days.
#      Default total working days = 30.


# Q45. Create grade() method to display grade
#      based on marks.
#      If marks are not supplied, display "Result Pending".


# Q46. Create mobile_bill() method to calculate
#      mobile recharge bill with or without GST.
#      Default GST = 18%.


# Q47. Create loan() method to calculate
#      total loan amount with or without interest.
#      Default interest rate = 8%.


# Q48. Create shopping() method to calculate
#      total price of products.
#      Accept product prices using *args
#      and apply a default discount of 10%.


# Q49. Create bank_transaction() method to perform
#      deposit, withdraw or check balance
#      based on the supplied transaction type.


# Q50. Create calculate() method to perform
#      addition, subtraction, multiplication,
#      division, square or cube based on
#      the supplied arguments and operator.