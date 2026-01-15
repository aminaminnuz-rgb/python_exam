class Rectangle:
    def __init__(self, length,breadth):
        self.length = length
        self.breadth = breadth

    def area(self):
        return self.length * self.breadth

    def perimeter(self):
        return 2 * (self.length + self.breadth)    
    
    def cmp(self, other):
        if self.area() > other.area():
            print("First has large area")
        elif self.area() < other.area():
            print("SEcind has Large area")
        else:
            print("Both have sam area")    

r1 = Rectangle(10, 5)
r2 = Rectangle(8, 6)        

print("Rectangle 1 - Area:",r1.area(),"perimeter:",r1.perimeter())
print("Rectangle 2 - ",r2.area(), "perimeter:",r2.perimeter())

r1.cmp(r2)

    