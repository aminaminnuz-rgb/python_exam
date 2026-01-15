class Publisher:
    def __init__(self,name):
        self.name = name

    def display(self):
        return f"Publisher Name: {self.name}"    
    
class Book(Publisher):
    def __init__(self, name, title, author):
        super().__init__(name)
        self.title = title
        self.author = author

    def display(self):
        return f"{super().display()}\nBook Title: {self.title}\n Book Author:{self.author}"    
        
    
class Python(Book):
    def __init__(self, name, title, author, price, pages):
        super().__init__(name, title, author)
        self.price = price
        self.pages = pages

    def display(self):
        return f"{super().display()}\n Book Price:{self.price}\n Book Pages:{self.pages}"   

p1 = Python("Book1", "Rich Dad poor dad", "Robert", "Rs. 599", 500)

print("Book Details\n",p1.display())
