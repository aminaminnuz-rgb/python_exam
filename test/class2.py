class Rectangle:
    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth

    def area(self):
        return self.length * self.breadth

    def __lt__(self, other):
        return self.area() < other.area()

r1 = Rectangle(10, 5)
r2 = Rectangle(8 , 7)

if r1 < r2:
    print("Rectangle 1 is greater")
elif r2 < r1:
    print("Rectangle 2 is greater")
else:
    print("Both are same")    