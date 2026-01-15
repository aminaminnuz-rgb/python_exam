class Currency:
    def __init__(self, amount, unit):
        self.amount = amount
        self.unit = unit

    def __eq__(self, other):
        if not isinstance(other, Currency):
            return NotImplemented
        return self.unit == other.unit
    
    #def __eq__(self, other):
        #return self.unit == other.unit

    
c1 = Currency(10000,"INR")   
c2 = Currency(4,"INR")  
 

if c1 == c2:
    print("Both Curency are same",)

else:
    print("Not same curriences")    


        