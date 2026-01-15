class Person:
    def __init__(self, name ,age):
        self.name = name
        self.age = age
    def display(self):
        return f"Name:{self.name}\n Age:{self.age}"    
    
class Employee(Person):
    def __init__(self, name, age, empid):
        super().__init__(name, age )
        self.empid = empid

    def display(self):
        return f"{super().display()}\n Employee ID:{self.empid}"    

class Faculty(Employee):
    def __init__(self, name, age, empid, department):
        super().__init__(name, age, empid)
        self.department = department

    def display(self):
        return f"{super().display()}\n Department:{self.department}"       

class Research(Faculty):
    def __init__(self, name, age, empid, department):
        super().__init__(name, age, empid, department)    

    def do_research(self):
        return f"{self.name} can conduct rearch."

r = Research("Amina", 21, "EMP120", "xxx")
print("Research Details:\n",r.display())         
print(r.do_research()) 
    