class Engine:
    def __init__(self,power):
        self.__power = power
    def display(self):
        return f"Power:{self.__power}"   
class Wheels:
    def __init__(self,size):
        self.__size = size

    def display(self):
        return f"Size:{self.__size}"    
    
class Car(Engine, Wheels):
    def __init__(self, power, size, model):
        Engine.__init__(self, power) 
        Wheels.__init__(self, size)
        self.__model = model

    def display(self):
        return f"{Engine.display(self)}\n {Wheels.display(self)}\n Models:{self.__model}"    
    
c = Car("xxx","yyy","www")
print("CAR DETAILS",c.display())