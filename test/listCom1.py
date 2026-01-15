#1
list1 = input("enter a word:\n")
vowels = [vw for vw in list1 if vw in 'aeiou']
print("Vowels are:",vowels)

#2

list2 = input("Enter few numbers:\n")
word = map(int,list2.split())
new = [w for w in word if w > 100]
print("New lits with number greaer 100 from the input given is",new)


#3

list3 = input("Enter some pos and neg numbers:\n")
new = map(int,list3.split(","))
pos = [p for p in new if p > 0]
print("Positive numbers in a given list are :",pos)




#4
cuurent_year = int(input("Enter a year:\n"))
future_year = int(input("Enter a year:\n"))

leap = [year for year in range(cuurent_year , future_year + 1)
        if year % 4 == 0 and year % 100 != 100 or year % 400 == 0]

print(f"{cuurent_year} to {future_year} has {leap} leap yeas ")


 




