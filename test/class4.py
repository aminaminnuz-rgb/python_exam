class Bank:
    def __init__(self, acc_no, name, acc_type, bal):
        self.acc_no = acc_no
        self.name = name
        self.acc_type = acc_type
        self.bal = bal

    def deposit(self, amount):
        if amount > 0:
            self.bal += amount

            print(f"Rs:{amount} depositd to bank and Current Balance is Rs:{self.bal}")    

    def withdraw(self, amount):
        if self.bal < amount:
            print("Insuccifient BAlance ")

        else:
            self.bal -= amount
            print(f"Rs:{amount} withdrwa from bank and Current Balance is Rs:{self.bal}")    

    def display(self):
        return f"\nAccount Number: {self.acc_no}\nName: {self.name}\nAcount Type: {self.acc_type}\nBalance: {self.bal}\n"        
    
b = Bank(200001890,"AMina","savings",2000000)

print("Bank Detais:",b.display())
b.deposit(50000)
b.withdraw(2500000)
b.withdraw(100000)




                    