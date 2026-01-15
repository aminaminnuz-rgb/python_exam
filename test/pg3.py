colr1 = input("enter somr colrs:\n").split(",")
colr2 = input("enter somr colrs:\n").split(",")

colr = [c for c in colr1 if c not in colr2]

print("Colrs ONly in Colr1",colr)



set1 = input("Enter Duplicated numbers:\n")
res = map(int,set1.split())
no_dupli = set(res)
print("After:\n",list(no_dupli))



my_list =[]
if my_list:
    print("List is NOT empty!\n")
else:
    print("Empty")    
