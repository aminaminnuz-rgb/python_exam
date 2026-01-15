class FruitBasket:
    def __init__(self, name, price):
        self.name= name
        self.price = price

    def display(self):
        return f"Fruit Name:{self.name}\nPrice per kg:{self.price}"    
    
    def __add__(self, other):
        if self.name == other.name:
            return FruitBasket(self.name, min(self.price , other.price))
        
        else:
            return FruitBasket(
                self.name + "&"  + other.name,
                f"{self.price},{other.price}"
            )

f1 = FruitBasket("Apple", 120)
f2 = FruitBasket("Apple", 150)  
f3=f1+f2          

print(f1.display())
print(f2.display())


print(f3.display())