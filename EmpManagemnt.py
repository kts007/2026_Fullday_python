class Person:
    def __init__(self, name, age, **kwargs):
        self.name = name
        self.age = age
        super().__init__(**kwargs)
        
class Employee(Person):
    def __init__(self, empid, salary, **kwargs):
        self.empid = empid
        self.salary = salary
        super().__init__(**kwargs)

class Department(Person):
    def __init__(self, deptname, deptlocation, **kwargs):
        self.deptname = deptname
        self.deptlocation = deptlocation
        super().__init__(**kwargs)
        
class Manager(Employee, Department):
    def __init__(self, allowance, **kwargs):
        self.allowance = allowance
        super().__init__(**kwargs)
        
    def calculate_salary(self):
        return self.salary * self.allowance
    
    def display_details(self):
        print("\n------------ Manager Details ------------")
        print("Name:", self.name)
        print("Age:", self.age)
        print("Employee ID:", self.empid)
        print("Salary:", self.salary)
        print("Departmrnt Name:", self.deptname)
        print("Department Location:", self.deptlocation)
        print("Management Allowance:", self.allowance)
        print("Gross Salary:", self.calculate_salary())
        
m1 = Manager(
    name = "Ram",
    age = 24,
    empid = 101,
    salary = 35000,
    deptname = "IT",
    deptlocation = "Ahmedabad",
    allowance = 10000
)

m1.display_details()

print("\n---------- MRO ----------")
for cls in Manager.mro():
    print(cls.__name__)