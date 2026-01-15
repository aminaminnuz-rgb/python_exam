class Person:
    def __init__(self,name,age):
        self.__name = name
        self.__age = age

    def display(self):
        return f"Name:{self.__name}\nAge:{self.__age}"    
    
    def __lt__(self, other):
        return self.__age < other.__age
    def __gt__(self, other):
        return self.__age > other.__age
    def __eq__(self, other):
        return self.__age == other.__age
    
p1= Person("Amina",21)    
p2 = Person("kichu", 20)

print(p1.display())
print(p2.display())
 
if p1 > p2: 
    print("p1 is older")
elif p1 < p2:
    print("p1 is elder than p2")  
else:
    print("Both of same")      