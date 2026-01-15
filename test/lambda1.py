# remove all string with len grearer than 5 from list og string

def remove_string(string):
    return list(filter(lambda x: len(x)<=5 , string))

x = input("Enter a string separeted by commas:\n").split(",")

print("After Removal",remove_string(x))
    

def increment_numbers(lst):
    return list(map(lambda x: x * 1.10 if x > 1000 else x * 1.05, lst))

# input from user
x = list(map(int, input("Enter integers separated by space:\n").split()))

print("Updated list:", increment_numbers(x))

def sq(side):
    area = lambda s: s * s 
    return area(side)
def rectangle(len,bre):
    area = lambda l, b: l * b
    return area(len,bre)

def triangle(br,hei):
    area = lambda b,h: 0.5* b * h
    return area(br,hei)

square = int(input("Enter the side of Squres"))
print("Area of Square:",sq(square))

rect1 = float(input("Enter the  length"))
rect2 = float(input("Enter the  breadth"))
print("Area of rectangle:",rectangle(rect1,rect2))

tri1 = float(input("Enter the  breadth"))
tri2 = float(input("Enter the  height"))
print("Area of triangle:",triangle(tri1,tri2))



