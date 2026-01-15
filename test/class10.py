class Complex:
    def __init__(self, real, img):
        self.__real = real
        self.__img = img

    def magnitude(self):
        return (self.__real **2 + self.__img **2)**0.5
    def __ge__(self,other):
        return self.magnitude() >= other.magnitude()   

    def display(self):
        return f"Real NUmber:{self.__real}\n Imaginary:{self.__img}" 
    
c1 = Complex(3,4)
c2 = Complex(1,2)

print(c1.display())
print(c2.display())

if c1 >= c2:
    print("c1 is grthan c2")

else:
    print("inverse")    



       