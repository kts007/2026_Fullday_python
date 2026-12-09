# operator overriding

class Calculator:
    def __init__(self,mark):
        self.marks = mark
        # sub1 90 // 10000address // sub1.marks = 90
        # sub2 80 // 50000address  # sub2.marks = 80 


    def __add__(self,other):
        # dunder method : megic method
        # double underscored methods : dunder
        print("Dunder add called")
        return  self.marks + other.marks 
            #       90  + 80 
    
    def __sub__(self,other):
            # dunder method : megic method
            # double underscored methods : dunder
            print("Dunder add called")
            return  self.marks - other.marks 
      
    def __mul__(self,other):
            # dunder method : megic method
            # double underscored methods : dunder
            print("Dunder add called")
            return  self.marks * other.marks 
    
    def __truediv__(self,other):
            # dunder method : megic method
            # double underscored methods : dunder
            print("Dunder add called")
            return  self.marks / other.marks 
    
    def __eq__(self,other):
            # dunder method : megic method
            # double underscored methods : dunder
            print("Dunder add called")
            return  self.marks == other.marks 
    
    def __ne__(self,other):
            # dunder method : megic method
            # double underscored methods : dunder
            print("Dunder add called")
            return  self.marks != other.marks 
               
    
# + - * /
# addition on objects 

sub1 = Calculator(90) # self 
sub2 = Calculator(80) # other

print("Addition : ",sub1 + sub2)

print("Subtraction : ",sub1 - sub2)

print("MUltiplication : ",sub1 * sub2)

print("Division : ",sub1/sub2)

print("is equal : ",sub1 == sub2)

print("is not equal to : ",sub1 != sub2)

# sub1 = Calculator("Ram") # self 
# sub2 = Calculator("Chandra") # other

# print(sub1 + sub2)







