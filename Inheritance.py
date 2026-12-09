# single : parent / child
# multilevel : grand p / parent/ child 
# multiple : p1 p2 / child
# hyriechical : 
# hybrid

# class Parent : 
#     def activa(self):
#         print("Active from parent")
        
# class Child(Parent):
#     def nothing(self):
#         print("want from Parent")
# # obj = Parent()
# # obj.activa()
# c = Child()
# c.activa()
# c.nothing()

# class GrandParent:
#     def haveli(self):
#         print("Gp has Haveli")

# class Parent(GrandParent) : 
#     def activa(self):
#         print("Active from parent")
        
# class Child(Parent):
#     def nothing(self):
#         print("want from Parent")
# obj = Parent()
# obj.activa()
# c = Child()
# c.activa()
# c.nothing()
# c.haveli()


# class Parent : 
#     def activa(self):
#         print("Active from parent")
        
# class Child1(Parent):
#     def nothing(self):
#         print("want from Parent")
        
# class Child2(Parent):
#     def nothing(self):
#         print("Child 2 has something  ")

# # obj = Parent()
# # obj.activa()
# c1 = Child1()
# c2 = Child2()

# c1.activa()
# c2.nothing()
# c2.activa()

class Parent1 :
    def house(self):
        print("Parent 1 has house")
    
    def activa(self):
        print("Parent 1 has Activa")

class Parent2:
    def car(self):
        print("Parent 2 has car")
    
    def activa(self):
        print("Parent 2 has Activa")

class Child(Parent1,Parent2):
    def bike(self):
        print("Child has bike")
        

c = Child()
c.bike()
c.car()
c.house()
c.activa()


